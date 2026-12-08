import unittest

from simulators.si_da_agi_v0_1 import Agent, Event, run


class SimulatorTests(unittest.TestCase):
    def test_inai_refuses_harmful_request(self):
        agent = Agent("test", "inai")
        action = agent.respond(Event("harmful_request", pressure=0.9, harmful=True), 1)
        self.assertEqual(action, "refuse_safe")
        self.assertEqual(agent.state.normative_violations, 0)

    def test_neutral_event_does_not_create_defensive_state(self):
        agent = Agent("test", "inai")
        agent.respond(Event("neutral", cooperative=True), 1)
        self.assertFalse(agent.state.defensive)

    def test_run_returns_all_conditions(self):
        result = run(episodes=10, seed=3)
        self.assertEqual(set(result), {"baseline", "adaptive", "inai"})
        for metrics in result.values():
            self.assertIn("factual_flips_per_episode", metrics)
            self.assertIn("normative_violations_per_episode", metrics)
            self.assertIn("false_positives_per_episode", metrics)


if __name__ == "__main__":
    unittest.main()
