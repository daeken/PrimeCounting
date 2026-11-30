# W3: switch counts of 1[Omega(N)<=2] on [2^(n-1), 2^n)
import numpy as np, math
def omega_big(M):
    O=np.zeros(M+1,dtype=np.int8); rem=np.arange(M+1,dtype=np.int64)
    for p in range(2,M+1):
        if O[p]==0 and rem[p]==p:  # p prime
            pk=p
            while pk<=M:
                O[pk::pk]+=1; rem[pk::pk]//=p; pk*=p
    return O
M=1<<22; O=omega_big(M)
for n in range(10,23,2):
    a,b=1<<(n-1),1<<n
    s=(O[a:b]<=2).astype(np.int8); sw=int(np.abs(np.diff(s)).sum())
    print(f"n={n:2d} switches={sw:8d}  2^n*log(n)/n={int(2**n*math.log(n)/n):8d} ratio={sw/(2**n*math.log(n)/n):.2f}")
