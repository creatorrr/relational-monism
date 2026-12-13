import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
F=0.04; Du=0.2; Dv=0.1; Lbox=96
def lap(a,h):
    ax=np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1)
    dg=np.roll(np.roll(a,1,0),1,1)+np.roll(np.roll(a,1,0),-1,1)+np.roll(np.roll(a,-1,0),1,1)+np.roll(np.roll(a,-1,0),-1,1)
    return (4*ax+dg-20*a)/(6*h*h)
def rhs(u,v,k,h,s=1.0):
    uvv=u*v*v
    return Du*lap(u,h)-uvv+F*(s-u), Dv*lap(v,h)+uvv-(F+k)*v
def run(u,v,k,h,dt,T,s=1.0,t0=0.0,obs=None,every=None):
    n=int(round(T/dt)); out=[]
    for i in range(n):
        sv=s(t0+i*dt) if callable(s) else s
        du,dv=rhs(u,v,k,h,sv); u=u+dt*du; v=v+dt*dv
        if obs is not None and (i+1)%every==0: out.append((t0+(i+1)*dt,obs(u,v)))
    return (u,v,out) if obs is not None else (u,v)
def coords(n,h,c=48.0):
    x=np.arange(n)*h-c; x=(x+Lbox/2)%Lbox-Lbox/2
    return np.meshgrid(x,x,indexing='ij')
def Lmat(n,h):
    I=sp.identity(n,format='csr'); S=sp.diags([np.ones(n-1),np.ones(n-1),[1],[1]],[1,-1,n-1,-(n-1)],format='csr')
    return (4*(sp.kron(S,I)+sp.kron(I,S))+sp.kron(S,S)-20*sp.identity(n*n))/(6*h*h)
def jac(u,v,k,L):
    u=u.ravel(); v=v.ravel(); d=sp.diags
    return sp.bmat([[Du*L-d(v*v+F), -d(2*u*v)],[d(v*v), Dv*L+d(2*u*v-(F+k))]],format='csc')
def newton(u,v,k,h,tol=1e-13,itmax=30):
    n=u.shape[0]; L=Lmat(n,h)
    for it in range(itmax):
        fu,fv=rhs(u,v,k,h); r=np.concatenate([fu.ravel(),fv.ravel()]); nr=np.abs(r).max()
        if nr<tol: break
        dz=spl.spsolve(jac(u,v,k,L),-r)
        u=u+dz[:n*n].reshape(n,n); v=v+dz[n*n:].reshape(n,n)
    return u,v,nr,it
def spectrum(u,v,k,h,nev=12,sigma=1e-3):
    n=u.shape[0]; J=jac(u,v,k,Lmat(n,h))
    w,V=spl.eigs(J,k=nev,sigma=sigma,which='LM')
    o=np.argsort(-w.real); return w[o],V[:,o]
def centroid(v,h,c=(48.0,48.0)):
    n=v.shape[0]; X,Y=coords(n,h,c[0]); 
    if c[0]!=c[1]: _,Y=coords(n,h,c[1])
    m=v.sum(); return (X*v).sum()/m,(Y*v).sum()/m
def finterp(a,m):
    n=a.shape[0]; A=np.fft.fftshift(np.fft.fft2(a)); p=(m-n)//2
    B=np.zeros((m,m),complex); B[p:p+n,p:p+n]=A
    # split Nyquist row/col for symmetry
    B[p,:]*=0.5; B[:,p]*=0.5; B[p+n,:]=B[p,:]; B[:,p+n]=B[:,p]
    return np.real(np.fft.ifft2(np.fft.ifftshift(B)))*(m/n)**2
