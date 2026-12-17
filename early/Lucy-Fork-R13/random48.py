import bounded_random as f
from shared import *
def run(job):
    f.CAP=48;f.MODES=['random']
    return f.checkfork(job) if 'reload' in sys.argv else f.trainfork(job)
if __name__=='__main__':
    with ProcessPoolExecutor(8) as p:
        for x in p.map(run,jobs):print(x,flush=True)
