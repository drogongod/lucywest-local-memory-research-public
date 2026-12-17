from pathlib import Path
import hashlib,shutil,json,os
here=Path.cwd()
pda=Path(r'H:\Sol LAB\PDA')
desk=Path.home()/'Desktop'/'Mamba_LucyWEST_Final_Form'
diary=Path(r'D:\Galatea Diary')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def copy(src,dst):
 assert src.exists()
 for p in sorted(src.rglob('*')) if src.is_dir() else [src]:
  if p.is_symlink():raise RuntimeError(p)
  if not p.is_file():continue
  dest=dst/p.relative_to(src) if src.is_dir() else dst
  assert not dest.exists(),dest
  dest.parent.mkdir(exist_ok=True,parents=True)
  shutil.copyfile(p,dest)
  h=sha(p);assert h==sha(dest)
  ledger.append([str(p),dest.as_posix(),p.stat().st_size,h])
 print(dst,len(ledger),flush=True)
if __name__=='__main__':
 ledger=[]
 for p in sorted(pda.iterdir()):
  if p.is_dir() and p.name.startswith(('Lucy-','WampYr-Mamba3-Native5-CPU')) and p.name not in ('Lucy-Training-Data','Lucy-Group-Room','Lucy-Context-Archive'):copy(p,Path('early')/p.name)
 copy(desk,Path('review'))
 for i in range(17,22):copy(here.parent/f'Lucy-R{i}',Path(f'Lucy-R{i}'))
 for name in ['FOR_CLAUDE_Lucy_Memory_Exchange_20261216.md','Lucy-Planned-Projects.md']:copy(here.parent/name,Path(name))
 for name in ['FOR_ChatGPT_index_branch_crossing_question_20261216.md','HANDOFF_FOR_ChatGPT_Lucy_Memory_Research_Exchange_20261216.md','GALATEA_ENGINEER_DIARY_20261214_LUCYWEST_LIGHTNING_PROGRESS_AND_LOCAL_CREDIT.txt','GALATEA_BOOK44_MAMBA_LUCYWEST_FUSION_BITLAB_RELATED_TIERED_MEMORY_20261214.txt']:copy(diary/name,Path('exchange')/name)
 with open('ORIGINS.json','x') as f:json.dump(ledger,f,indent=1)

