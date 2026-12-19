import subprocess as s,tempfile,pathlib,unittest,concurrent.futures

def git(p,*args,check=True):
 return s.run(['git','-C',str(p),*args],check=check,capture_output=True,text=True)
class TestCAS(unittest.TestCase):
 def test_concurrent_claim(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d); remote=p/'remote'; remote.mkdir(); git(remote,'init','--bare','--initial-branch=queue'); a=p/'a'; b=p/'b'; git(p,'clone',str(remote),str(a))
   for k,v in [('user.name','Test'),('user.email','test@example.invalid')]: git(a,'config',k,v)
   (a/'task.json').write_text('{"state":"pending"}'); git(a,'add','.'); git(a,'commit','-m','seed'); git(a,'push','origin','queue'); git(p,'clone',str(remote),str(b)); git(b,'config','user.name','Test'); git(b,'config','user.email','test@example.invalid')
   for x in (a,b):
    (x/'task.json').write_text('{"owner":"'+x.name+'"}'); git(x,'add','.'); git(x,'commit','-m','claim')
   with concurrent.futures.ThreadPoolExecutor(2) as pool: results=list(pool.map(lambda x:git(x,'push','origin','queue',check=False).returncode,(a,b)))
   self.assertEqual(sorted(c==0 for c in results),[False,True])
if __name__=='__main__': unittest.main()
