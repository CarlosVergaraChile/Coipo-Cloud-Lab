import unittest
from context_router import checkpoint, FIELDS
from worker_adapter import plan_analysis


class TestWorkerAdapter(unittest.TestCase):
    def test_live_profile(self):
        w = dict(online=True, effective_status="idle", capabilities=dict(zero_extra_cost=True), executors=["ollama"])
        c = checkpoint({k: k for k in FIELDS})
        p = plan_analysis({"workers": [w]}, c)
        self.assertEqual(p["agent"], "ollama")
        self.assertEqual(p["session_mode"], "manual_handoff")
        self.assertIsNone(plan_analysis({"workers": [w | dict(online=False)]}, c))
        self.assertIsNone(plan_analysis({"workers": [w | dict(capabilities={})]}, c))

    def test_stateless_fresh_session_and_guards(self):
        w = dict(
            online=True,
            effective_status="idle",
            capabilities=dict(
                zero_extra_cost=True,
                ollama_models=["qwen2.5:1.5b"],
                stateless_executors=["ollama"],
            ),
            executors=["ollama"],
        )
        c = checkpoint({k: k for k in FIELDS})
        p = plan_analysis({"workers": [w]}, c)
        self.assertEqual(p["session_mode"], "fresh_session")
        self.assertIsNone(plan_analysis({"workers": [w]}, c, switches={"ollama": "OFF"}))
        self.assertIsNone(
            plan_analysis(
                {"workers": [w | dict(capabilities=dict(zero_extra_cost=True, memory_guard_active=True))]},
                c,
            )
        )
