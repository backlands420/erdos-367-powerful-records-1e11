import sys
from fractions import Fraction
N=int(sys.argv[1]); M=N+8
spf=list(range(M+1))
for i in range(2,int(M**.5)+1):
    if spf[i]==i:
        for j in range(i*i,M+1,i):
            if spf[j]==j: spf[j]=i
B=[1]*(M+1)
for m in range(2,M+1):
    x=m; r=1
    while x>1:
        p=spf[x]; a=0; pa=1
        while x%p==0: x//=p; a+=1; pa*=p
        if a>=2: r*=pa
    B[m]=r
import math
for k in range(2,9):
    best=None
    for n in range(2,N+1):
        P=1
        for i in range(k): P*=B[n+i]
        q=Fraction(P,n*n)
        if best is None or q>best:
            best=q; print(k,n,"%.10g"%(P/(n*n)),"%.6f"%(math.log(P)/math.log(n)) if P>1 else "0.000000",P)
