#!/usr/bin/env python3
"""CPEA-TAE MEI-1 v0.4: contextual adaptive memory under representational drift.

Synthetic class-incremental continual-learning benchmark. No task identifier is
provided to the model. Five conditions share an explicit byte budget:
sequential, replay, functional_fixed, contextual_adaptive, hybrid.

This is a small falsifiable engineering benchmark, not a model of biological
memory, consciousness, or production LLM internals.
"""
from __future__ import annotations
import argparse, csv, json, math, random
from pathlib import Path
from typing import Dict, List, Tuple
import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

N_CLASSES = 4
INPUT_DIM = 2
HIDDEN_DIM = 32
MEMORY_BUDGET_BYTES = 8192
# Explicit approximate payload accounting; excludes Python/container overhead.
REPLAY_BYTES = INPUT_DIM * 4 + 8
FUNCTION_BYTES = INPUT_DIM * 4 + 8 + N_CLASSES * 4

class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.Sequential(nn.Linear(INPUT_DIM, 48), nn.Tanh(),
                                     nn.Linear(48, HIDDEN_DIM), nn.Tanh())
        self.head = nn.Linear(HIDDEN_DIM, N_CLASSES)
        self.register_buffer("basis", torch.eye(HIDDEN_DIM))
    def forward(self, x):
        z = self.encoder(x) @ self.basis
        return self.head(z), z

def set_seed(seed: int):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)

def make_class_data(cls: int, n: int, seed: int, train: bool):
    rng = np.random.default_rng(seed + cls * 100003 + (0 if train else 9000001))
    angle = 2 * math.pi * cls / N_CLASSES
    center = np.array([1.25 * math.cos(angle), 1.25 * math.sin(angle)])
    x = rng.normal(0.0, 0.72, size=(n, 2)) + center
    x[:, 1] += 0.12 * np.sin(1.7 * x[:, 0] + cls * 0.4)
    x = np.clip(x, -3.0, 3.0).astype(np.float32)
    y = np.full(n, cls, dtype=np.int64)
    return torch.from_numpy(x), torch.from_numpy(y)

def loader(x, y, batch_size, seed):
    gen = torch.Generator().manual_seed(seed)
    return DataLoader(TensorDataset(x, y), batch_size=batch_size, shuffle=True, generator=gen)

def accuracy_seen(model, upto: int, n: int, seed: int):
    vals=[]
    model.eval()
    with torch.no_grad():
        for c in range(upto + 1):
            x,y=make_class_data(c,n,seed,False)
            pred=model(x)[0].argmax(1)
            vals.append(float((pred==y).float().mean().item()))
    return float(np.mean(vals)), vals

def orthogonal_drift(model, seed: int, opt):
    """Change latent coordinates while preserving logits at the boundary."""
    g=torch.Generator().manual_seed(seed)
    a=torch.randn((HIDDEN_DIM,HIDDEN_DIM),generator=g)
    q,r=torch.linalg.qr(a)
    signs=torch.sign(torch.diag(r)); signs[signs==0]=1
    rot=q @ torch.diag(signs)
    with torch.no_grad():
        model.basis.copy_(model.basis @ rot)
        model.head.weight.copy_(model.head.weight @ rot)
    # Adam elementwise moments are not rotation-equivariant; reset transformed head.
    opt.state.pop(model.head.weight,None)

def class_balanced_add(memory: Dict[int, List[Tuple[torch.Tensor,int]]],
                       cls: int, x: torch.Tensor, y: torch.Tensor,
                       capacity: int, seed: int):
    memory.setdefault(cls, [])
    memory[cls].extend([(x[i].clone(),int(y[i])) for i in range(len(x))])
    per=max(1,capacity // (cls+1))
    rng=np.random.default_rng(seed)
    for c in list(memory):
        items=memory[c]
        if len(items)>per:
            idx=rng.choice(len(items),size=per,replace=False)
            memory[c]=[items[int(i)] for i in idx]
    per=max(1,capacity // len(memory))
    for c,items in memory.items():
        if len(items)>per:
            idx=rng.choice(len(items),size=per,replace=False)
            memory[c]=[items[int(i)] for i in idx]

def flatten_replay(mem):
    items=[it for c in sorted(mem) for it in mem[c]]
    if not items: return None,None
    return torch.stack([z[0] for z in items]), torch.tensor([z[1] for z in items],dtype=torch.long)

def select_contextual_probes(model, x, y, existing, capacity, seed):
    """Select probes using uncertainty plus latent distance; not semantic novelty."""
    model.eval()
    with torch.no_grad():
        logits,z=model(x); probs=logits.softmax(1)
        entropy=-(probs*probs.clamp_min(1e-8).log()).sum(1)/math.log(N_CLASSES)
        chosen=[]
        for c in sorted(set(y.tolist())):
            ids=(y==c).nonzero().flatten()
            old=[e["z_ref"] for e in existing if e["label"]==int(c)]
            if old:
                oldz=torch.stack(old)
                d=torch.cdist(z[ids],oldz).min(1).values
                d=d/(d.mean().clamp_min(1e-6))
            else:
                d=torch.ones(len(ids))
            score=0.55*entropy[ids]+0.45*(d/(1+d))
            order=torch.argsort(score,descending=True)
            take=max(1,capacity//max(1,N_CLASSES))
            chosen.extend(int(ids[j]) for j in order[:take])
        chosen=chosen[:capacity]
        entries=[]
        for i in chosen:
            entries.append({"x":x[i].clone(),"label":int(y[i]),
                            "target":probs[i].detach().clone(),
                            "original":probs[i].detach().clone(),
                            "z_ref":z[i].detach().clone()})
    return entries

def contextual_reconsolidate(model, entries, ema: float, confidence: float):
    """Update soft targets only on confident, label-consistent observations."""
    if not entries: return 0,0.0
    model.eval(); updated=0
    with torch.no_grad():
        for e in entries:
            p=model(e["x"].unsqueeze(0))[0].softmax(1).squeeze(0)
            if int(p.argmax())==e["label"] and float(p.max())>=confidence:
                e["target"]=((1-ema)*e["target"]+ema*p).detach()
                e["target"]=(e["target"]/e["target"].sum()).detach()
                updated+=1
    return updated, updated/len(entries)

def train_condition(condition: str, seed: int, args):
    set_seed(seed)
    model=Net(); opt=torch.optim.Adam(model.parameters(),lr=args.lr)
    replay: Dict[int,List[Tuple[torch.Tensor,int]]]={}
    functional=[]; rows=[]
    replay_cap=MEMORY_BUDGET_BYTES//REPLAY_BYTES
    functional_cap=MEMORY_BUDGET_BYTES//FUNCTION_BYTES
    half=MEMORY_BUDGET_BYTES//2
    hybrid_replay_cap=half//REPLAY_BYTES
    hybrid_function_cap=(MEMORY_BUDGET_BYTES-half)//FUNCTION_BYTES
    for cls in range(N_CLASSES):
        x,y=make_class_data(cls,args.train_n,seed+101,True)
        rx,ry=flatten_replay(replay)
        if condition in ("replay","hybrid") and rx is not None:
            tx,ty=torch.cat([x,rx]),torch.cat([y,ry])
        else: tx,ty=x,y
        model.train()
        for ep in range(args.epochs):
            for bx,by in loader(tx,ty,args.batch_size,seed+cls*100+ep):
                logits,_=model(bx)
                loss=nn.functional.cross_entropy(logits,by)
                if condition in ("functional_fixed","contextual_adaptive","hybrid") and functional:
                    mx=torch.stack([e["x"] for e in functional])
                    mt=torch.stack([e["target"] for e in functional])
                    ml=model(mx)[0]
                    loss=loss+args.distill_weight*nn.functional.kl_div(
                        nn.functional.log_softmax(ml,dim=1),mt,reduction="batchmean")
                opt.zero_grad(); loss.backward(); opt.step()
        if condition in ("replay","hybrid") and cls<N_CLASSES-1:
            cap=replay_cap if condition=="replay" else hybrid_replay_cap
            class_balanced_add(replay,cls,x,y,cap,seed+2000+cls)
        if condition in ("functional_fixed","contextual_adaptive","hybrid") and cls<N_CLASSES-1:
            cap=functional_cap if condition!="hybrid" else hybrid_function_cap
            add=select_contextual_probes(model,x,y,functional,cap,seed+3000+cls)
            functional.extend(add)
            if len(functional)>cap:
                byclass={c:[e for e in functional if e["label"]==c] for c in range(cls+1)}
                quota=max(1,cap//(cls+1)); kept=[]
                for c,es in byclass.items(): kept.extend(es[:quota])
                functional=kept[:cap]
        recon_count=0; recon_fraction=0.0
        if condition=="contextual_adaptive":
            recon_count,recon_fraction=contextual_reconsolidate(
                model,functional,args.ema,args.confidence_gate)
        if cls<N_CLASSES-1:
            orthogonal_drift(model,seed+7000+cls,opt)
        mean_acc,per_class=accuracy_seen(model,cls,args.test_n,seed+101)
        if functional:
            model.eval()
            with torch.no_grad():
                mx=torch.stack([e["x"] for e in functional])
                now=model(mx)[0].softmax(1)
                orig=torch.stack([e["original"] for e in functional])
                drift=float(nn.functional.mse_loss(now,orig).item())
                target=torch.stack([e["target"] for e in functional])
                recon_drift=float(nn.functional.mse_loss(target,orig).item())
        else: drift=float("nan"); recon_drift=float("nan")
        replay_n=sum(len(v) for v in replay.values())
        mem_bytes=replay_n*REPLAY_BYTES+len(functional)*FUNCTION_BYTES
        rows.append({"seed":seed,"condition":condition,"stage":cls,
                     "mean_accuracy":mean_acc,
                     "old_class_accuracy":float(np.mean(per_class[:-1])) if cls else float("nan"),
                     "new_class_accuracy":per_class[-1],
                     "per_class_accuracy":json.dumps(per_class),
                     "functional_drift_mse":drift,"target_reconsolidation_drift_mse":recon_drift,
                     "reconsolidated_items":recon_count,"reconsolidated_fraction":recon_fraction,
                     "replay_items":replay_n,"functional_probes":len(functional),
                     "estimated_memory_bytes":int(mem_bytes)})
    return rows

def summarize(rows):
    final=[r for r in rows if r["stage"]==N_CLASSES-1]
    out={}
    metrics=["mean_accuracy","old_class_accuracy","new_class_accuracy",
             "functional_drift_mse","target_reconsolidation_drift_mse","estimated_memory_bytes"]
    for cond in sorted({r["condition"] for r in final}):
        out[cond]={}
        for metric in metrics:
            a=np.array([r[metric] for r in final if r["condition"]==cond],dtype=float)
            a=a[np.isfinite(a)]
            out[cond][metric]={"mean":float(a.mean()) if len(a) else None,
                               "sd":float(a.std(ddof=1)) if len(a)>1 else (0.0 if len(a)==1 else None),
                               "n":int(len(a))}
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--seeds",nargs="+",type=int,default=[17,29,43,61,79])
    p.add_argument("--epochs",type=int,default=12)
    p.add_argument("--train-n",type=int,default=320)
    p.add_argument("--test-n",type=int,default=500)
    p.add_argument("--batch-size",type=int,default=64)
    p.add_argument("--lr",type=float,default=0.002)
    p.add_argument("--distill-weight",type=float,default=0.30)
    p.add_argument("--ema",type=float,default=0.10)
    p.add_argument("--confidence-gate",type=float,default=0.80)
    p.add_argument("--output",type=Path,default=Path("results"))
    args=p.parse_args(); torch.set_num_threads(1); args.output.mkdir(parents=True,exist_ok=True)
    all_rows=[]; conditions=["sequential","replay","functional_fixed","contextual_adaptive","hybrid"]
    for seed in args.seeds:
        for cond in conditions:
            print(f"Running seed={seed}, condition={cond}",flush=True)
            all_rows.extend(train_condition(cond,seed,args))
    csv_path=args.output/"mei1_v04_results.csv"
    with csv_path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(all_rows[0].keys())); w.writeheader(); w.writerows(all_rows)
    summary=summarize(all_rows)
    (args.output/"mei1_v04_summary.json").write_text(json.dumps(summary,indent=2))
    protocol={"version":"0.4.0","seeds":args.seeds,"classes":N_CLASSES,
              "task_regime":"class-incremental; no task ID supplied to model",
              "conditions":conditions,"memory_budget_bytes":MEMORY_BUDGET_BYTES,
              "replay_item_bytes":REPLAY_BYTES,"functional_item_bytes":FUNCTION_BYTES,
              "epochs_per_stage":args.epochs,"train_examples_per_class":args.train_n,
              "test_examples_per_class":args.test_n,"distill_weight":args.distill_weight,
              "reconsolidation_ema":args.ema,"confidence_gate":args.confidence_gate,
              "coordinate_drift":"orthogonal latent-coordinate rotation at class boundaries; logits invariant at transform instant",
              "memory_accounting":"payload estimate; excludes Python/tensor/container overhead",
              "warning":"synthetic engineering benchmark only; not biological or LLM-mechanism evidence"}
    (args.output/"mei1_v04_protocol.json").write_text(json.dumps(protocol,indent=2))
    print("FINAL SUMMARY\n"+json.dumps(summary,indent=2))

if __name__=="__main__": main()
