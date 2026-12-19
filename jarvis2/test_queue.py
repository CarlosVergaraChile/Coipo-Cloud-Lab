import unittest
from queue_state import transition,audit
class Tests(unittest.TestCase):
 def setUp(self): self.t=dict(state='pending',budget_known=True)
 def test_claim(self):
  a=transition(self.t,'claim',0,'a'); self.assertRaises(ValueError,transition,a,'claim',1,'b')
 def test_recovery(self):
  a=transition(self.t,'claim',0,'a'); b=transition(a,'claim',61,'b'); self.assertEqual(b['fence'],2); self.assertRaises(ValueError,transition,b,'finish',62,'a',1)
 def test_done(self):
  a=transition(self.t,'claim',0,'a'); b=transition(a,'finish',1,'a',1); self.assertRaises(ValueError,transition,b,'claim',2,'b')
 def test_budget(self): self.assertRaises(ValueError,transition,self.t|{'budget_known':False},'claim',0,'a')
 def test_audit(self): self.assertNotEqual(audit('x',{'a':1}),audit('x',{'a':2}))
if __name__=='__main__': unittest.main()
