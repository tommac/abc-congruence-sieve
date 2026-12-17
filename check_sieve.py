"""Finite test of congruence-sieve false positives. It does not test a limit."""
from math import gcd

X = 2**18
M = 12
# alpha=1, beta=1/3 and eta=1/6. Keep both summand radicals <= 2 X^(1/3).
rads = [1]*(X+1)
for p in range(2,X+1):
    if rads[p] == 1:
        for n in range(p,X+1,p):
            rads[n] *= p

# Lower and upper endpoints are strict. The sum always lies below X.
def candidates(lo, hi, residue):
    return [n for n in range(lo+1, hi) if n % M == residue and rads[n] <= 128]

totals = []
for x1,x2 in [(1,2),(2,9),(3,4),(4,5),(0,1)]:
    assert gcd(x1,x2,M)==1
    count = 0
    for u in candidates(X//8,X//4,x1):
        for v in candidates(3*X//8,X//2,x2):
            if gcd(u,v)!=1:
                continue
            w = u+v
            r,s = sorted((rads[u],rads[v]))
            if r*s*s>=w or rads[w]**2<=X or r*s*rads[w]<w:
                continue
            assert w<X and gcd(u,w)==gcd(v,w)==1
            assert (u%M,v%M)==(x1,x2)
            assert (r*s)**3< w**2
            assert r*s*rads[w] >= w > r*s*s
            count += 1
    totals.append(count)
print("False positives in five primitive residue classes, with a summand radical cap",totals)
assert sum(totals)>0
# Recover Reyssat's valuation-preserving modulus for Y=5.
a,b,c = 2,3**10*109,23**5
assert a+b==c
def valuation(n,p):
    v = 0
    while n%p==0:
        v += 1
        n //= p
    return v
modulus = 1
for p in (2,3,5):
    modulus *= p**(1+valuation(a*b*c,p))
assert modulus == 4*3**11*5
for i in range(1,17):
    for p in (2,3,5):
        for n in (a,b,c):
            assert valuation(n+modulus*i,p)==valuation(n,p)
print("Valuation-preserving modulus through prime five",modulus)
print("PASS")
