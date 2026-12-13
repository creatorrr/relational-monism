import numpy as np, time, json, sys, gs
from scipy.special import k0
from scipy.optimize import curve_fit
k=0.067
def disk_source(m, cx=56, cy=48):
    n=96*m; Q=2*n
    q=np.arange(Q); ci=((q+m)//(2*m))%96   # coarse cell index of each half-cell
    CI,CJ=np.meshgrid(ci,ci,indexing='ij')
    dx=(CI-cx+48)%96-48; dy=(CJ-cy+48)%96-48
    M=((dx*dx+dy*dy)<=5).astype(float)
    M=np.roll(np.roll(M,1,0),1,1)            # node j uses half-cells 2j-1,2j
    return M.reshape(n,2,n,2).mean((1,3))
def metrics(u,v,h):
    n=u.shape[0]; c=int(round(48/h)); vm=v.max(); prof=v[c,c:]
    i=np.where(prof<vm/2)[0][0]; rh=h*((i-1)+(prof[i-1]-vm/2)/(prof[i-1]-prof[i]))
    d=1-u[c,c:c+int(40/h)]; r=np.arange(len(d))*h; sel=(r>=10)&(r<=30)
    p,_=curve_fit(lambda r,a,l:np.log(a*k0(r/l)),r[sel],np.log(d[sel]),p0=[1,2.2])
    return dict(vmax=vm,umin=u.min(),r_half=rh,mass_v=v.sum()*h*h,deficit=(1-u).sum()*h*h,screen_len=p[1])
if __name__=="__main__":
    res={}
    base=np.load('rest_h1.npz'); u1,v1=base['u'],base['v']
    for m,dt in [(1,1.0),(1,0.1),(2,0.4),(2,0.1),(4,0.1)]:
        h=1.0/m; n=96*m; key=f'h={h},dt={dt}'; t=time.time()
        if m==1: u,v=u1,v1; nr=0
        else:
            u,v,nr,it=gs.newton(gs.finterp(u1,n),gs.finterp(v1,n),k,h)
        R=dict(newton_res=float(nr)); R.update(metrics(u,v,h))
        if dt in (1.0,0.4) or m==4:
            w,_=gs.spectrum(u,v,k,h,nev=8); R['eigs']=[(float(x.real),float(x.imag)) for x in w]
        S=disk_source(m); R['source_area']=S.sum()*h*h
        for amp in (0.02,0.1):
            sf=lambda t,amp=amp: 1-amp*S if t<100-1e-9 else 1.0
            obs=lambda uu,vv: gs.centroid(vv,h)[0]
            marks=[100,300,600,2000]; uu,vv=u.copy(),v.copy(); t0=0; out={}
            for T in marks:
                uu,vv=gs.run(uu,vv,k,h,dt,T-t0,s=sf,t0=t0); t0=T; out[T]=float(gs.centroid(vv,h)[0])
            R[f'centre_amp{amp}']=out
            if amp==0.1: np.savez(f'late_m{m}_dt{dt}.npz',u=uu,v=vv)
        R['secs']=time.time()-t; res[key]=R; print(key,json.dumps(R),flush=True)
    json.dump(res,open('step2.json','w'),indent=1)
    
