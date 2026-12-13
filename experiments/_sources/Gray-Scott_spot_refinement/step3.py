import numpy as np, json, gs
from math import erf, sqrt
from step2 import disk_source
k=0.067; sig=0.05
def fshift(a,dx,h):  # translate field by +dx in x (physical units)
    n=a.shape[0]; kx=2*np.pi*np.fft.fftfreq(n,d=h)
    return np.real(np.fft.ifft(np.fft.fft(a,axis=0)*np.exp(-1j*kx*dx)[:,None],axis=0))
def cert(va,vb,m):
    n=va.shape[0]//m; d=(va-vb).reshape(n,m,n,m).mean((1,3))
    return erf(np.linalg.norm(d)/(2*sqrt(2)*sig))
def pulse(u,v,h,dt,S,amp,T,dur=100):
    sf=lambda t: 1-amp*S if t<dur-1e-9 else 1.0
    return gs.run(u,v,k,h,dt,T,s=sf)
base=np.load('rest_h1.npz'); out={}
for m,dt in [(1,1.0),(2,0.4)]:
    h=1.0/m; n=96*m
    if m==1: u0,v0=base['u'],base['v']
    else: u0,v0,_,_=gs.newton(gs.finterp(base['u'],n),gs.finterp(base['v'],n),k,h)
    cx=lambda v: gs.centroid(v,h)[0]
    # A: left disk, lowering 0.1 for 100, read at 2000
    uA,vA=pulse(u0,v0,h,dt,disk_source(m,cx=40),0.1,2000); cA=cx(vA)
    # B: translated resting field, evolved 2000, displacement tuned by secant so centres match
    d0,d1=cA,cA*1.05; f=lambda d: gs.run(fshift(u0,d,h),fshift(v0,d,h),k,h,dt,2000)
    uB,vB=f(d0); e0=cx(vB)-cA
    for it in range(4):
        uB,vB=f(d1); e1=cx(vB)-cA
        if abs(e1)<1e-7: break
        d0,d1,e0=d1,d1-e1*(d1-d0)/(e1-e0),e1
    R=dict(centreA=cA,shiftB=d1,centre_mismatch=cx(vB)-cA,
           pre_matched=cert(vA,vB,m),pre_unmoved=cert(vA,v0,m))
    probes={'disk_above':disk_source(m,cx=48,cy=56),'disk_30deg':disk_source(m,cx=55,cy=52)}
    X,Y=gs.coords(n,h); r=np.hypot(X,Y); probes['ring']=((r>=6)&(r<9)).astype(float)
    for name,S in probes.items():
        for delay in (100,300,1000):
            a=pulse(uA,vA,h,dt,S,0.1,delay)[1]; b=pulse(uB,vB,h,dt,S,0.1,delay)[1]; c=pulse(u0,v0,h,dt,S,0.1,delay)[1]
            R[f'{name}@{delay}']=(cert(a,b,m),cert(a,c,m))
    out[f'h={h}']=R; print(h,json.dumps(R),flush=True)
json.dump(out,open('step3.json','w'),indent=1)
