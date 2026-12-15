import os
i,o=[os.getenv(f'MAKEFUN_{x}_DIR','/'+x.lower())+'/'for x in('INPUT','OUTPUT')];f,=os.listdir(i);o=open(o+f[:-2]+'out','w');l=open(i+f).read().split();n=1
while l[n:]:
 r=int(l[n]);n+=2;w=len(l[n])+1;s='#'*w+'#'.join(l[n:n+r])+'#'*w;n+=r;a,t=map(s.index,'SE');q=v={a};d=0
 while q and t not in q:q={p+x for p in q for x in(1,-1,w,-w)if s[p+x]>'#'}-v;v|=q;d+=1
 print(d if q else-1,file=o)