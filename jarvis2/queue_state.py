"""Pure state transitions; caller MUST commit with remote fast-forward CAS."""
import hashlib,json

def transition(t, action, now, owner='', fence=None, ttl=60):
    t=dict(t)
    if action=='claim':
        if t['state']=='done' or (t['state']=='running' and t['expires_at']>now): raise ValueError('unavailable')
        if t.get('budget_known') is not True: raise ValueError('budget unknown')
        if ttl<=0 or not owner: raise ValueError('invalid lease')
        t.update(state='running',owner=owner,expires_at=now+ttl,fence=t.get('fence',0)+1)
    elif action=='finish':
        if t['state']!='running' or t['owner']!=owner or t['fence']!=fence or t['expires_at']<=now: raise ValueError('stale lease')
        t.update(state='done')
    else: raise ValueError('unknown action')
    return t

def audit(previous, event):
    return hashlib.sha256(json.dumps([previous,event],sort_keys=True,separators=(',',':')).encode()).hexdigest()
