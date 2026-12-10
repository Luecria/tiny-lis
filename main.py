from glob import*
from bisect import*
p=glob('/input/*.in')[0]
i=map(int,open(p).read().split())
o=open('/output/'+p[7:-2]+'out','w')
next(i)
for n in i:
 a=[]
 for _ in range(n):
  x=next(i);j=bisect_left(a,x);a[j:j+1]=x,
 print(len(a),file=o)
