import tempfile,pathlib,unittest,concurrent.futures,json
from git_queue import git,claim,finish
class Test(unittest.TestCase):
 def test_race_recovery(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d); r=p/'remote'; r.mkdir(); git(r,'init','--bare','--initial-branch=queue'); a=p/'a'; git(p,'clone',str(r),str(a)); (a/'task.json').write_text(json.dumps(dict(state='pending',budget_known=True))); git(a,'add','.'); git(a,'-c','user.name=Test','-c','user.email=test@example.invalid','commit','-m','seed'); git(a,'push','origin','queue')
   with concurrent.futures.ThreadPoolExecutor(2) as pool: results=list(pool.map(lambda x:claim(str(r),'task',x,0),['a','b']))
   self.assertEqual(sum(x is not None for x in results),1); self.assertIsNone(claim(str(r),'task','c',59)); self.assertEqual(claim(str(r),'task','c',60)['fence'],2)
   winner=next(x for x in results if x is not None); self.assertIsNone(finish(str(r),'task',winner['owner'],1,61,'a'*64)); self.assertEqual(finish(str(r),'task','c',2,61,'b'*64)['state'],'done'); self.assertEqual(finish(str(r),'task','c',2,62,'b'*64)['state'],'done'); self.assertIsNone(finish(str(r),'task','c',2,62,'a'*64))
if __name__=='__main__': unittest.main()
