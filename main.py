import glob;i,=glob.glob('/input/*');a=open(i);next(a);i=open(i.replace('in','out'),'w')
for h in a:
 n,c=map(int,h.split());c+=1;g=list('#'*c+''.join(map(next,[a]*n))+'#'*c);x=g.index('E');b=[(g.index('S'),0)]
 for j,d in b:
  for k in j-c,j+c,j-1,j+1:
   if g[k]>'#':g[k]='#';b+=(k,d+1),
 print(dict(b).get(x,-1),file=i)