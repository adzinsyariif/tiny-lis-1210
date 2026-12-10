from bisect import*
import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
o=''
for _ in[0]*next(a):
 b=[]
 for _ in[0]*next(a):
  v=next(a);j=bisect_left(b,v);b[j:j+1]=v,
 o+=str(len(b))+'\n'
open('/output/'+f[:-2]+'out','w').write(o)
