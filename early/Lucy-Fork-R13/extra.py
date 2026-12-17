import bounded as f
from shared import *
# Use the identical fork functions, changing only node budget and mode.
def extra(job):
    for cap,mode in [(1,'fixed'),(48,'seek')]:
        f.CAP=cap;f.MODES=[mode]
        f.trainfork(job)
    return stem(*job)
def reload(job):
    for cap,mode in [(1,'fixed'),(48,'seek')]:
        f.CAP=cap;f.MODES=[mode]
        f.checkfork(job)
    return stem(*job)
if __name__=='__main__':
    with ProcessPoolExecutor(6) as p:
        for x in p.map(reload if 'reload' in sys.argv else extra,jobs):print(x,flush=True)
