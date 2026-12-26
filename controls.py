"""Reject inadmissible algebraic data, contact times and near misses."""
from check import *
from copy import deepcopy
rows=json.loads(Path('examples.json').read_text())
count=0
def reject(row,challenge=False):
    global count
    try:verify(row,challenge)
    except ValueError:count+=1
    else:raise ArithmeticError('incorrect record passed')
for row in rows:
    reject(row,True)
    reject(dict(row,word=row['word'][:-1]))
    reject(dict(row,word=row['word'][::-1]))
    reject(dict(row,word=[True]+row['word'][1:]))
    reject(dict(row,gaps=[['0']]+row['gaps'][1:]))
    z=deepcopy(row)
    z['middle'][0][0]=str(rat(z['middle'][0][0])+Q(1,10**40))
    reject(z)
    if len(row['gaps'])>=4:
        z=deepcopy(row)
        # Large gaps can preserve a word in some chains. Shrink the next
        # gap to force a collision before the prescribed secondary contact.
        z['gaps'][2]=['1/10000000000']
        reject(z)
r=rows[0]
for key,val in [('middle',[]),('middle',[['1']]),('bracket',['0','1']),('poly',['0']),
                ('poly',['-1','0','1']),('word',[]),('extra','x'),('middle',[['-1']])]:
    reject(dict(r,**{key:val}))
print(count,'invalid, near-miss or insufficient trials rejected')
