import json, subprocess, tempfile, pathlib, re

def git(p,*args):
 return subprocess.run(['git','-C',str(p),*args],capture_output=True,text=True,check=True).stdout

def claim(remote, task, owner, now, ttl=60, retries=3):
 if not re.fullmatch(r'[A-Za-z0-9_-]+',task) or not owner or ttl<=0: raise ValueError('invalid input')
 for _ in range(retries):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d); git(p,'clone','--branch','queue','--single-branch',remote,'.'); f=p/(task+'.json'); t=json.loads(f.read_text())
   if t.get('budget_known') is not True or t['state']=='done' or (t['state']=='running' and t['expires_at']>now): return None
   t.update(state='running',owner=owner,expires_at=now+ttl,fence=t.get('fence',0)+1)
   f.write_text(json.dumps(t,sort_keys=True)); git(p,'add',f.name); git(p,'-c','user.name=COIPO','-c','user.email=coipo@example.invalid','commit','-m','claim '+task)
   try: git(p,'push','origin','HEAD:refs/heads/queue'); return t
   except subprocess.CalledProcessError: pass
 raise RuntimeError('push failed; state unknown, reconcile before effects')

def finish(remote, task, owner, fence, now, result_sha, retries=3):
 if not re.fullmatch(r'[A-Za-z0-9_-]+',task) or not re.fullmatch(r'[0-9a-f]{64}',result_sha): raise ValueError('invalid input')
 for _ in range(retries):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d); git(p,'clone','--branch','queue','--single-branch',remote,'.'); f=p/(task+'.json'); t=json.loads(f.read_text())
   if t['state']=='done':
    return t if (t.get('owner'),t.get('fence'),t.get('result_sha'))==(owner,fence,result_sha) else None
   if t['state']!='running' or t['owner']!=owner or t['fence']!=fence or t['expires_at']<=now: return None
   t.update(state='done',result_sha=result_sha)
   f.write_text(json.dumps(t,sort_keys=True)); git(p,'add',f.name); git(p,'-c','user.name=COIPO','-c','user.email=coipo@example.invalid','commit','-m','finish '+task)
   try: git(p,'push','origin','HEAD:refs/heads/queue'); return t
   except subprocess.CalledProcessError: pass
 raise RuntimeError('completion uncertain; reconcile before retrying external effects')
