#!/usr/bin/env python3
"""Corollary B3 check (growing-identity.md section 5): pass rate of introspective kernels
against the bound from their intersection with the constants. Runtime about 80 s."""
# Pass rate of the introspective kernel {x in R_N^x : x^N = sigma_N(x)}, R_N = (Z/N)[X]/(X^r - 1), N = pq,
# against the bound g^2/((p-1)(q-1)), g = gcd(p-1, q-1), from intersecting with the constants.
# By CRT the kernel is ker_p x ker_q, so each prime is enumerated separately.
from math import gcd
from itertools import product
from sympy import primerange, jacobi_symbol
def polymulmod(a,b,l,r):
    c=[0]*r
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: c[(i+j)%r]=(c[(i+j)%r]+ai*bj)%l
    return c
def pw(a,e,l,r):
    res=[1]+[0]*(r-1); b=list(a)
    while e:
        if e&1: res=polymulmod(res,b,l,r)
        b=polymulmod(b,b,l,r); e>>=1
    return res
def sig(a,k,l,r):
    c=[0]*r
    for i,ai in enumerate(a): c[(i*k)%r]=(c[(i*k)%r]+ai)%l
    return c
def trim(f):
    while f and f[-1]==0: f.pop()
    return f
def pgcd(f,g,l):
    f=trim(list(f)); g=trim(list(g))
    while g:
        # f mod g
        inv=pow(g[-1],-1,l)
        while len(f)>=len(g) and f:
            c=f[-1]*inv%l; s=len(f)-len(g)
            for i,gi in enumerate(g): f[s+i]=(f[s+i]-c*gi)%l
            trim(f)
        f,g=g,f
    return f
def local(l,N,r):
    mod=[l-1]+[0]*(r-1)+[1]  # X^r - 1
    units=ker=0
    for a in product(range(l),repeat=r):
        if len(pgcd(list(a),mod,l))!=1: continue
        units+=1
        if pw(a,N,l,r)==sig(a,N%r,l,r): ker+=1
    return units,ker
viol=0;n=0;worst=0
for r in (2,3,5):
    for p in primerange(3,30 if r<5 else 14):
        for q in primerange(p+1,32 if r<5 else 14):
            if r in (p,q): continue
            N=p*q
            up,kp=local(p,N,r); uq,kq=local(q,N,r)
            rate=kp*kq/(up*uq); g=gcd(p-1,q-1); bound=g*g/((p-1)*(q-1))
            n+=1; worst=max(worst,rate/bound)
            if rate>bound+1e-12: viol+=1; print("VIOLATION",p,q,r,rate,bound)
print("introspective kernel in R_N^x: cases",n,"violations",viol,"max rate/bound %.4f"%worst)
# Jacobi-twisted constants: |{c : c^(N-1) (c/N) = 1}| <= (2g)^2
bad=cnt=0
for p in primerange(3,60):
    for q in primerange(p+1,80):
        N=p*q;g=gcd(p-1,q-1)
        k=sum(1 for c in range(1,N) if gcd(c,N)==1 and (pow(c,N-1,N)*jacobi_symbol(c,N))%N==1)
        cnt+=1; bad+= k>4*g*g
print("Jacobi-twisted constants: pairs",cnt,"violations of |K cap C| <= (2g)^2:",bad)
