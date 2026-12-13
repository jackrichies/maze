import glob;c,=glob.glob('/input/*');a=open(c);next(a);c=open(c.replace('in','out'),'w')
for r in a:
 d,p=map(int,r.split());p+=1;s=list(a.read(d*p)+p*'#');n,b=map(s.index,'ES');b=[(b,0)]
 for o,e in b:
  for i in o-p,o+p,o-1,o+1:
   if s[i]>'#':s[i]='#';b+=(i,e+1),
 print(dict(b).get(n,-1),file=c)