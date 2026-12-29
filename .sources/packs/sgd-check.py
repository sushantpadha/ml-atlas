import numpy as np
rng=np.random.default_rng(0)
s2,w0=1.0,3.0
def exact(k,eta,B=1,g0=w0**2):
    r=(1-eta)**2
    return 0.5*(r**k*g0+eta**2*s2/B*(1-r**k)/(1-r))
floor=lambda eta,B=1: eta*s2/(2*B*(2-eta))
bound=lambda k,eta,B=1: (1-eta)**k*(0.5*w0**2-eta*s2/(2*B))+eta*s2/(2*B)
def sim(k,eta,B=1,R=400000):
    w=np.full(R,w0)
    for _ in range(k): w=(1-eta)*w+eta*rng.normal(0,np.sqrt(s2/B),R)
    return 0.5*np.mean(w**2)
print("floor table")
for eta in (0.01,0.1,0.5,1.0):
    print(eta,"exact",floor(eta),"bound",eta*s2/2,"ratio",floor(eta)/(eta*s2/2))
for k in (0,1,10,20,50,100):
    print("k",k,"exact",exact(k,0.1),"sim",sim(k,0.1),"bound",bound(k,0.1))
for eta in (0.1,0.5,1.0): assert abs(sim(80,eta)-exact(80,eta))/exact(80,eta)<0.02
for k in range(0,200):
    for eta in (0.01,0.1,0.7,1.0): assert exact(k,eta)<=bound(k,eta)+1e-12
def first(eta,target,g0=w0**2):
    k=0
    while exact(k,eta,g0=g0)>target:k+=1
    return k
t=2*floor(0.01)
k1=first(0.1,2*floor(0.1)); g=2*exact(k1,0.1); k2=first(0.01,t,g0=g)
print("decay: target",t,"two stage",k1,k2,k1+k2,"gap at switch",g/2,"const small",first(0.01,t))
print("scaling")
for m in (1,2,4,8,10,16,19): print(m,"eta",0.1*m,"floor",floor(0.1*m,m),"bound",0.1*s2/2)
for m in (1,2,4,8):
    k=0
    while exact(k,0.1*m,m)>2*floor(0.1):k+=1
    print(" B",m,"steps to",2*floor(0.1),k,"examples",k*m)
# 1/k steps
w_end=lambda K:s2/(2*K)
print("eta=1/k",[ (K,w_end(K)) for K in (10,100,1000)])
for beta in (2.0,0.2):
    a=0.5*w0**2; v=w0**2; out=[]
    for k in range(1,100001):
        eta=beta/(1+k); v=(1-eta)**2*v+eta**2*s2
        if k in (10,100,1000,10000,100000): out.append((k,v/2))
    print("beta",beta,out)
# averaging
eta=0.5
for K in (100,1000):
    R=20000; w=np.zeros(R); S=np.zeros(R)
    for k in range(K): S+=w; w=(1-eta)*w+eta*rng.normal(0,1,R)
    print("avg K",K,0.5*np.mean((S/K)**2),"pred",s2/(2*K),"last",0.5*np.mean(w**2),floor(eta))
# momentum noise floor
def mfloor(eta,b,h=1): return eta*s2*(1+b)/(2*(1-b)*(2*(1+b)-eta*h))
for eta,b in ((0.1,0),(0.1,0.9),(1.0,0.0),(0.01,0.9)):
    R=100000; w=np.zeros(R); p=np.zeros(R)
    for k in range(1500):
        w,p=w-eta*(w+rng.normal(0,1,R))+b*(w-p),w
    print("mom",eta,b,0.5*np.mean(w**2),mfloor(eta,b),"sgd step eta/(1-b)",floor(eta/(1-b)) if eta/(1-b)<2 else None)
# GD vs heavy ball, kappa=100
H=np.array([1.0,100.0]); e0=np.array([1.0,1.0])
def run(eta,b,tol=1e-6):
    w=e0.copy(); p=e0.copy(); k=0
    while np.linalg.norm(w)>tol*np.linalg.norm(e0):
        w,p=w-eta*H*w+b*(w-p),w; k+=1
    return k
rb=(10-1)/(10+1)
print("GD",2/101,99/101,run(2/101,0),"HB",4/121,rb**2,rb,run(4/121,rb**2))
print("HB floor per dir", [mfloor(4/121,rb**2,h)*1 for h in (1,100)], "GD",[ (2/101)/(2*(2-2/101*h)) for h in (1,100)])
# Lessard counterexample
df=lambda x: 25*x if x<1 else (x+24 if x<2 else 25*x-24)
al,be=4/36,(4/6)**2
x=p=3.3; hist=[]
for k in range(3000):
    x,p=x-al*df(x)+be*(x-p),x; hist.append(x)
print("lessard alpha beta",al,be,[round(v,4) for v in hist[-6:]])
# without replacement
a=np.arange(10.0); B=4; m=[rng.choice(a,B,replace=False).mean() for _ in range(200000)]
print("wor",np.var(m),a.var()/B*(10-B)/9,"wr",a.var()/B)
