from glob import*;i=glob('/input/*')[0];a=iter(open(i).read().split());f=open(i.replace('in','out'),'w').write;next(a)
for r in a:
 c=int(next(a))+1;g=list('#'*c+'#'.join(map(next,[a]*int(r)))+'#'*c);e=g.index('E');q=[(g.index('S'),0)]
 for j,d in q:
  if j==e:break
  for k in(j+1,j-1,j+c,j-c):
   if g[k]!='#':g[k]='#';q+=(k,d+1),
 else:d=-1
 f('%d\n'%d)