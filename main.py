from bisect import*
import os
g=next
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
o=open('/output/'+f[:-2]+'out','w')
for _ in' '*g(d):
 t=[]
 for _ in' '*g(d):x=g(d);t[(j:=bisect_left(t,x)):j+1]=x,
 print(len(t),file=o)