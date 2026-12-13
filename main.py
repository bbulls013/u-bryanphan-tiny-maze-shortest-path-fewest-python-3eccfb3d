import glob
n,=glob.glob('/input/*')
a=iter(open(n).read().split());N=lambda:int(next(a));o=open('/output/'+n[7:-2]+'out','w')
for _ in' '*N():
 r,w=N(),N()+1;g='#'.join(map(next,[a]*r))+'#'*w;e,s=map(g.index,'ES');f=v={s};d=1
 while{e}-f and f:
  f={j for i in f for j in(i-1,i+1,i-w,i+w)if g[j]>'#'}-v;v|=f;d+=1
 print(d*(e in f)-1,file=o)