import unittest
from context_router import select, rollover, checkpoint, resume, FIELDS

class TestContextRouter(unittest.TestCase):
    def test_minimum_tools(self):
        p=dict(id="local",available=True,zero_extra_cost=True,capabilities=["repo_read","sandbox_test","web_read"])
        self.assertEqual(select("code",[p],["repo_read","sandbox_test","web_read"]),dict(provider="local",tools=["repo_read","sandbox_test"]))
        self.assertIsNone(select("code",[p],["repo_read"]))
    def test_fallback(self):
        p=dict(id="a",available=False,zero_extra_cost=True,capabilities=[])
        q=dict(id="b",available=True,zero_extra_cost=True,capabilities=[])
        self.assertEqual(select("analysis",[p,q],[])["provider"],"b")
        self.assertIsNone(select("analysis",[q|dict(zero_extra_cost=None)],[]))
    def test_rollover(self):
        self.assertFalse(rollover(69,100))
        self.assertTrue(rollover(70,100))
        self.assertFalse(rollover(None,None))
        self.assertTrue(rollover(None,None,context_failure=True))
    def test_checkpoint(self):
        state={k:k for k in FIELDS}
        c=checkpoint(state)
        self.assertEqual(resume(c,dict(id="gemini",fresh_session=True))["state"],state)
        self.assertEqual(resume(c,dict(id="chatgpt"))["mode"],"manual_handoff")
        with self.assertRaises(ValueError): resume(c|dict(payload="{}"),dict(id="b"))
        with self.assertRaises(ValueError): checkpoint({})
