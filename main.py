import os
from bisect import bisect_left as B
d=os.listdir('/input')[0]
a=list(map(int,open('/input/'+d).read().split()))
i=1;o=[]
for _ in range(a[0]):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  p=B(t,x)
  if p==len(t):t.append(x)
  else:t[p]=x
 i+=n;o.append(str(len(t)))
os.makedirs('/output',exist_ok=True)
open('/output/'+d[:-3]+'.out','w').write('\n'.join(o)+'\n')
