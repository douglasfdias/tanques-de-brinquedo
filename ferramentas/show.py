import sys,json
for l in sys.stdin:
  try:
    d=json.loads(l);print(d['simMin'],'heap',d['heapMB'],'glGeos',d['glGeos'],'objs',d['objs'],'tris',d.get('tris'),'cpu',d['cpuMsPerFrame'],'max',d.get('maxMs'),'spk>50',d.get('spikes'),'rmax',d.get('rmax'),'OBS',d['OBS'],'PICK',d['PICK'],'fields',d['fields'],'progs',d['progs'],'q',d['qual'],'minAP',d.get('minAP'))
  except Exception: 
    if not l.startswith(('- ','If a','Allowed','Use the','[agent')): print(l.strip())
