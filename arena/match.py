"""Run one lane of the predeclared paired evaluation after selection is complete."""
from rank import load
from genetics import *
from measure import run
import sys,time
def run_match(key):
    lock=load('freeze')
    versions=lock['paired_tests'][key]
    for v in versions:assert sha((D/(v+'.js')).read_text())==lock['sha256'][v]
    run(key+'-test','test',[D/(v+'.js') for v in versions],[1200,2200,3200],64,True)
if __name__=='__main__':
    run_match(sys.argv[1])
    print('finish',time.strftime('%F %T'))
