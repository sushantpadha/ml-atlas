"""Numbers behind the initialisation source pack. Run one part: python initialisation-check.py a|b|c|d|e|f|g"""
import sys, math, numpy as np, torch
from scipy.optimize import brentq
torch.set_num_threads(2); torch.manual_seed(0)
g=torch.Generator().manual_seed(0)
part=sys.argv[1]
def orth(B,n):
    Q,R=torch.linalg.qr(torch.randn(B,n,n,generator=g)); return Q*torch.sign(torch.diagonal(R,dim1=1,dim2=2))[:,None,:]
x_,w_=np.polynomial.hermite_e.hermegauss(200); w_=w_/w_.sum()
Phi=lambda z:.5*(1+np.vectorize(math.erf)(z/2**.5)); pdf=lambda z:np.exp(-z*z/2)/math.sqrt(2*math.pi)
sg=lambda z:1/(1+np.exp(-z))
acts={'tanh':(np.tanh,lambda z:1/np.cosh(z)**2),'sigmoid':(sg,lambda z:sg(z)*(1-sg(z))),
 'relu':(lambda z:np.maximum(z,0),lambda z:(z>0)*1.),'gelu':(lambda z:z*Phi(z),lambda z:Phi(z)+z*pdf(z)),
 'silu':(lambda z:z*sg(z),lambda z:sg(z)+z*sg(z)*(1-sg(z)))}
E=lambda f,q:float((w_*f(math.sqrt(q)*x_)).sum())
if part=='a':  # finite width: tangent and forward norms
    for kind,n,L,B in [('gauss-relu',100,50,1500),('gauss-relu',400,50,400),('gauss-lin',100,50,1500),('orth-relu',100,50,800)]:
        x=torch.randn(B,n,generator=g); x/=x.norm(dim=1,keepdim=True); u=torch.randn(B,n,generator=g); u/=u.norm(dim=1,keepdim=True)
        for l in range(L):
            W=orth(B,n) if 'orth' in kind else torch.randn(B,n,n,generator=g)/n**.5
            c=2**.5 if 'relu' in kind else 1
            h=c*(W@x[...,None])[...,0]; t=c*(W@u[...,None])[...,0]
            if 'relu' in kind: m=(h>0).float(); x=h*m; u=t*m
            else: x,u=h,t
        for nm,v in(('forward',x),('tangent',u)):
            s=(v**2).sum(1); print(kind,n,L,nm,'mean %.3f se %.3f median %.3f varlog %.3f meanlog %.3f'%(s.mean(),s.std()/B**.5,s.median(),s.log().var(),s.log().mean()))
if part=='b':  # spectrum of JJ^T for critical networks
    for kind,n,L in [('gauss-lin',400,1),('gauss-lin',400,10),('gauss-relu',400,10),('gauss-relu',400,50),('orth-relu',400,10),('orth-relu',400,50),('orth-lin',400,50)]:
        R=[]
        for r in range(6):
            x=torch.randn(n,generator=g).double(); J=torch.eye(n).double()
            for l in range(L):
                W=(orth(1,n)[0] if 'orth' in kind else torch.randn(n,n,generator=g)/n**.5).double()
                if 'relu' in kind: h=2**.5*W@x; m=(h>0).double(); x=h*m; J=2**.5*m[:,None]*(W@J)
                else: J=W@J
            s=torch.linalg.svdvals(J)**2; R.append((s.mean(),s.var()/s.mean()**2,s.max(),(s<1e-3).double().mean()))
        a=np.mean(R,0); print(kind,n,L,'mean ev %.3f  relvar %.2f  smax(J) %.2f  frac ev<1e-3 %.3f'%(a[0],a[1],a[2]**.5,a[3]))
if part=='c':  # fixed points, chi, critical points
    def qstar(phi,sw,sb,q=1.):
        for _ in range(20000):
            q2=sw*E(lambda z:phi(z)**2,q)+sb
            if abs(q2-q)<1e-13: break
            q=q2
        return q
    for sw in(.5,1,1.5,2,4):
        q=qstar(acts['tanh'][0],sw,0.05); c=sw*E(lambda z:acts['tanh'][1](z)**2,q); print('tanh sb2=.05 sw2',sw,'q* %.4f chi %.4f xi_grad %.1f'%(q,c,-1/math.log(c)))
    for qv in(.01,.1,.5,1,1.5): # critical curve param by q
        for a in('tanh','sigmoid','gelu','silu'):
            sw=1/E(lambda z:acts[a][1](z)**2,qv); sb=qv-sw*E(lambda z:acts[a][0](z)**2,qv); print('crit',a,'q',qv,'sw2 %.4f sb2 %.4f'%(sw,sb))
    for a in acts:
        print(a,'at q=1: E phi^2 %.4f  E phiprime^2 %.4f'%(E(lambda z:acts[a][0](z)**2,1.) if a!='relu' else .5,E(lambda z:acts[a][1](z)**2,1.) if a!='relu' else .5))
if part=='d':  # ReLU variances, computed scales
    for nm,f in(('1/n',.5),('2/n',1),('1/(3n)',1/6),('2.2/n',1.1)):
        print(nm,[ (L,'%.2e'%f**L) for L in(10,22,30,50)])
    n=512;B=64
    for c in(1,2,1/3):
        x=torch.randn(B,n,generator=g);x/=x.norm(dim=1,keepdim=True)
        for l in range(30): x=torch.relu((torch.randn(B,n,n,generator=g)@x[...,None])[...,0]*(c/n)**.5)
        print('sim',c,'%.2e'%(x**2).sum(1).mean())
if part=='e':  # correlation map
    c=0.
    for l in range(1,1001):
        c=(math.sqrt(1-c*c)+c*(math.pi-math.acos(c)))/math.pi
        if l in(1,2,3,5,10,20,50,100,1000): print(l,'c %.5f 1-c %.6f 9pi^2/2l^2 %.6f'%(c,1-c,4.5*math.pi**2/l**2))
if part=='f':  # residual growth, zero-mean branch W2 relu(W1 x) and ReLU-output branch
    n=200;B=300
    for L in(20,100):
        for nm,al in(('1',1.),('1/sqrtL',L**-.5),('1/L',1/L)):
            for out in(0,1):
                x=torch.randn(B,n,generator=g);x/=x.norm(dim=1,keepdim=True)
                for l in range(L):
                    v=(torch.randn(B,n,n,generator=g)@x[...,None])[...,0]*(2/n)**.5
                    if out: b=torch.relu(v)
                    else: b=(torch.randn(B,n,n,generator=g)@torch.relu(v)[...,None])[...,0]/n**.5
                    x=x+al*b
                s=(x**2).sum(1); print(L,'alpha',nm,'relu-out' if out else 'zero-mean','mean %.4g  (1+a^2)^L %.4g'%(s.mean(),(1+al*al)**L))
if part=='g':  # backprop: ReLU random head vs GAP head; deep tanh vs chi^L ; TP2 square example
    n=300;B=100
    for L in(10,20):
        Ws=[torch.randn(B,n,n,generator=g)*(2/n)**.5 for _ in range(L)]
        x=torch.randn(B,n,generator=g);xs=[];ms=[]
        for W in Ws:
            h=(W@x[...,None])[...,0]; m=(h>0).float(); x=h*m; ms.append(m)
        for nm,d in(('random',torch.randn(B,n,generator=g)),('average',torch.ones(B,n))):
            s0=(d**2).sum(1)
            for W,m in zip(Ws[::-1],ms[::-1]): d=(W.mT@(d*m)[...,None])[...,0]
            r=(d**2).sum(1)/s0; print('relu',nm,L,'mean ratio %.3f se %.3f'%(r.mean(),r.std()/B**.5))
    n=1000; r=[];mm=[]
    for k in range(20):
        W=torch.randn(n,n,generator=g)/n**.5; x=torch.ones(n); h=W@x
        for i,v in enumerate((torch.ones(n),torch.randn(n,generator=g))):
            d=W.T@(2*h*v); (r,mm)[i].append((d.mean().item(),(d**2).mean().item()))
    print('square: average head mean,2nd moment',np.mean(r,0),' random head',np.mean(mm,0),'GIA predicts 0, 4')
    n=500;B=20;L=30
    for sw in(1.,1.76,3.):
        phi,dp=acts['tanh'];q=1.
        for _ in range(5000): q=sw*E(lambda z:phi(z)**2,q)+.05
        chi=sw*E(lambda z:dp(z)**2,q); x=torch.randn(B,n,generator=g)*q**.5; h=x; W_=[];D=[]
        for l in range(L):
            W=torch.randn(B,n,n,generator=g)*(sw/n)**.5; h=(W@torch.tanh(h)[...,None])[...,0]+.05**.5*torch.randn(B,n,generator=g); W_.append(W); D.append(1-torch.tanh(h)**2)
        d=torch.randn(B,n,generator=g); s0=(d**2).sum(1)
        for W,m in zip(W_[::-1],D[::-1]): d=(W.mT@(d*m)[...,None])[...,0]
        print('tanh sw2',sw,'chi %.4f chi^L %.3e sim %.3e'%(chi,chi**L,((d**2).sum(1)/s0).mean()),'h^2 %.3f q* %.3f'%((h**2).mean(),q))
if part=='h':  # per-layer growth of squared gradients: plain, batch norm, layer norm (ReLU, random head)
    n=500;B=128;L=50
    for kind in('none','bn','ln'):
        o=[]
        for r in range(3):
            x=torch.randn(B,n,generator=g);hs=[]
            for l in range(L):
                h=x@(torch.randn(n,n,generator=g)*(2/n)**.5).T
                if l==0:h.requires_grad_()
                h.retain_grad();hs.append(h);z=h
                if kind!='none':
                    a=0 if kind=='bn' else 1; z=(h-h.mean(a,keepdim=True))/h.std(a,keepdim=True,unbiased=False)
                x=torch.relu(z)
            (x*torch.randn(B,n,generator=g)).sum().backward(); G=[h.grad.pow(2).mean().item() for h in hs]; o.append((G[5]/G[-6])**(1/(L-11)))
        print(kind,np.round(o,4))
    print('pi/(pi-1)',math.pi/(math.pi-1))
