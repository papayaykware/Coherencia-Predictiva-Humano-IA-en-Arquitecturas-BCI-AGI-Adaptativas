import sys
from pathlib import Path
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from mei1_v04 import Net, orthogonal_drift, MEMORY_BUDGET_BYTES, REPLAY_BYTES, FUNCTION_BYTES

def test_orthogonal_drift_preserves_logits():
    torch.manual_seed(101)
    model = Net()
    opt = torch.optim.Adam(model.parameters(), lr=0.001)
    x = torch.randn(37, 2)
    before = model(x)[0].detach().clone()
    orthogonal_drift(model, 202, opt)
    after = model(x)[0].detach()
    assert torch.max(torch.abs(before - after)).item() < 1e-5

def test_memory_item_accounting():
    assert REPLAY_BYTES == 16
    assert FUNCTION_BYTES == 32
    assert MEMORY_BUDGET_BYTES == 8192
    assert (MEMORY_BUDGET_BYTES // REPLAY_BYTES) * REPLAY_BYTES <= MEMORY_BUDGET_BYTES
    assert (MEMORY_BUDGET_BYTES // FUNCTION_BYTES) * FUNCTION_BYTES <= MEMORY_BUDGET_BYTES
