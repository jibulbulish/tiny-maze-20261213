from glob import*
f,=glob('/input/*');a=[*open(f)];i=1;w=open('/output/'+f[7:-2]+'out','w')
while a[i:]:
 R,C=map(int,a[i].split());i+=1;C+=1;g='#'*C+''.join(a[i:i+R])+'#'*C;i+=R;d={g.find('S'):0};q=[*d]
 for x in q:
  for k in 1,-1,C,-C:
   if g[y:=x+k]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(g.find('E'),-1),file=w)