import glob;o,=glob.glob('/input/*');c=open(o);next(c);o=open(o.replace('in','out'),'w')
for n in c:
 e,i=map(int,n.split());i+=1;d=list(c.read(e*i)+i*'#');r,s=map(d.index,'ES');s=[(s,0)]
 for p,b in s:
  for a in p-i,p+i,p-1,p+1:
   if d[a]>'#':d[a]='#';s+=(a,b+1),
 print(dict(s).get(r,-1),file=o)