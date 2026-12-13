import numpy as np, time, gs
k=0.067; n=96; h=1.0
X,Y=gs.coords(n,h); r2=X**2+Y**2
m=r2<=25; u=np.where(m,0.5,1.0); v=np.where(m,0.25,0.0)
t=time.time(); u,v=gs.run(u,v,k,h,1.0,4000); print('settle',time.time()-t,'vmax',v.max())
u,v,res,it=gs.newton(u,v,k,h); print('newton',res,it)
np.savez('rest_h1.npz',u=u,v=v)
# shape
vm=v.max(); prof=v[48,48:]; 
i=np.where(prof<vm/2)[0][0]; rh=(i-1)+(prof[i-1]-vm/2)/(prof[i-1]-prof[i])
print('vmax',vm,'umin',u.min(),'half-height radius',rh,'mass v',v.sum(),'deficit',(1-u).sum())
d=1-u[48,48:]; rr=np.arange(len(d))
for a,b in [(10,20),(14,24),(20,30)]:
    p=np.polyfit(rr[a:b],np.log(d[a:b]),1); print('decay length fit',a,b,-1/p[0])
print('turnover 1/(F+k)',1/(gs.F+k))
w,V=gs.spectrum(u,v,k,h,nev=14); print('eigs',np.round(w,7))
