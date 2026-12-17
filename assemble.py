from verify import *
import zipfile
main=sorted(Path('.').glob('0*.md'))
add=[Path('FOR_CLAUDE_Lucy_Memory_Exchange_20261216.md'),Path('Lucy-Planned-Projects.md'),Path('Lucy-R17/FOR_CLAUDE_CROSSING.md')]
add+=[Path(f'Lucy-R{i}/FOR_CLAUDE_R{i}.md') for i in range(21,16,-1)]
add+=[Path('early/Lucy-Capacity-R11/R11_HANDOFF.md'),Path('early/Lucy-Corroboration-R10/START_HERE.md'),Path('review/Astra_handoff.md'),Path('review/HANDOFF.md')]
add+=sorted(Path('exchange').glob('*.md'))
text='\n\n---\n\n'.join(('' if p in main else '## Preserved appendix | '+p.as_posix()+'\n\n')+p.read_text(encoding='utf-8-sig') for p in main+add)
for ext in ['md','txt']:Path('FULL-HANDOFF.'+ext).open('x',encoding='utf8').write(text)
print('Combined text',len(text),len(main),len(add),flush=True)
with open('FILES.sha256','x',encoding='utf8') as f:
 for p in sorted(Path('.').rglob('*')):
  if p.is_file() and p.name!='FILES.sha256':f.write(sha(p)+'  '+p.as_posix()+'\n')
root=Path.cwd()
archive=root.parent/(root.name+'.zip')
with zipfile.ZipFile(archive,'x',allowZip64=True) as z:
 for p in sorted(Path('.').rglob('*')):
  if p.is_file():z.write(p,root.name+'/'+p.as_posix(),compress_type=zipfile.ZIP_STORED if p.suffix.lower() in ('.npz','.zip','.gz','.png') else zipfile.ZIP_DEFLATED,compresslevel=1)
h=sha(archive)
archive.with_suffix('.zip.sha256').open('x').write(h+'  '+archive.name+'\n')
print(h,archive.stat().st_size)

