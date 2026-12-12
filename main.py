import os
from bisect import*
d,=os.listdir('/input')
a=map(int,open('/input/'+d).read().split())
o='';n=next
for _ in[0]*n(a):
 t=[]
 for x in map(n,[a]*n(a)):
  p=bisect_left(t,x);t[p:p+1]=x,
 o+=f'{len(t)}\n'
os.makedirs('/output',exist_ok=1)
open('/output/'+d[:-2]+'out','w').write(o)
