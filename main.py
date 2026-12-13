from glob import*;i=glob('/input/*')[0];a=iter(open(i).read().split()[1:]);f=open(i.replace('in','out'),'w')
for r in a:
 c=int(next(a))+1;g=list('#'*c+'#'.join(map(next,[a]*int(r)))+'#'*c);e=g.index('E');q=[(g.index('S'),0)]
 for j,d in q:
  for k in(j-c,j+c,j-1,j+1):
   if g[k]>'#':g[k]='#';q+=(k,d+1),
 print(dict(q).get(e,-1),file=f)