import unittest
from context_router import checkpoint, FIELDS
from worker_adapter import plan_analysis
class TestWorkerAdapter(unittest.TestCase):
    def test_live_profile(self):
        w=dict(online=True,effective_status="idle",capabilities=dict(zero_extra_cost=True),executors=["ollama"])
        c=checkpoint({k:k for k in FIELDS})
        p=plan_analysis({"workers":[w]},c)
        self.assertEqual(p["agent"],"ollama")
        self.assertEqual(p["session_mode"],"manual_handoff")
        self.assertIsNone(plan_analysis({"workers":[w|dict(online=False)]},c))
        self.assertIsNone(plan_analysis({"workers":[w|dict(capabilities={})]},c))
