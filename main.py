import os
from bisect import*
e=os.environ
I,O=e['MAKEFUN_INPUT_DIR'],e['MAKEFUN_OUTPUT_DIR']
f,=os.listdir(I)
q=open(O+'/'+f[:-2]+'out','w')
for s in open(I+'/'+f).readlines()[2::2]:
 a=[]
 for x in map(int,s.split()):
  i=bisect_left(a,x);a[i:i+1]=x,
 print(len(a),file=q)
