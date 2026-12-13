import glob
n,=glob.glob('/input/*')
a=iter(open(n).read().split());N=lambda:int(next(a));o=open('/output/'+n[7:-2]+'out','w')
for _ in' '*N():
 r,w=N(),N()+1;g='#'.join(map(next,[a]*r))+'#'*w;s,e=map(g.index,'SE');f=v={s};d=1
 while f and{e}-f:f={i+k for k in(1,-1,-w,w)for i in f if'#'<g[i+k]}-v;v|=f;d+=1
 print(d*(e in f)-1,file=o)