import subprocess,time,requests,numpy as np,os,json,hashlib
from pathlib import Path
from contextlib import contextmanager
@contextmanager
def cpu():
 blob=Path(r'G:\blobs\sha256-970aa74c0a90ef7482477cf803618e776e173c007bf957f635f1015bfcfef0e6')
 assert hashlib.sha256(blob.read_bytes()).hexdigest()==blob.name[7:]
 base='http://127.0.0.1:18732'
 import socket
 with socket.socket() as s:s.bind(('127.0.0.1',18732))
 env=dict(os.environ,PATH=str(Path('cpu').resolve())+';'+os.environ['SystemRoot']+r'\System32')
 p=subprocess.Popen(['cpu/llama-server.exe','-m',str(blob),'--host','127.0.0.1','--port','18732','--embedding','-ngl','0','-c','2048','-np','1','-t','2','-tb','2','--no-webui','--offline'],env=env,stderr=open('embed.log','a'),creationflags=subprocess.CREATE_NO_WINDOW|subprocess.BELOW_NORMAL_PRIORITY_CLASS)
 try:
  session=requests.Session();session.trust_env=False
  for _ in range(120):
   assert p.poll() is None,p.returncode
   try:
    if session.get(base+'/health',timeout=2).ok:break
   except requests.RequestException:pass
   time.sleep(.25)
  else:raise TimeoutError
  def get(qq):
   r=session.post(base+'/v1/embeddings',json={'input':qq,'model':'nomic-embed-text'},timeout=60);r.raise_for_status()
   a=np.array([x['embedding'] for x in sorted(r.json()['data'],key=lambda x:x['index'])])
   assert a.shape==(len(qq),768) and np.isfinite(a).all()
   return a
  yield get
 finally:
  if p.poll() is None:p.terminate()
  p.wait()
if __name__=='__main__':
 with cpu() as get:print(get(['hello','test']).shape)
