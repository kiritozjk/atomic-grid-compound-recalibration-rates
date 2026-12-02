"""R17 corroboration only: exact finite calculations and rate algebra."""
from fractions import Fraction as F
from itertools import product
from math import floor, sqrt
from random import Random

rng = Random(20261202)
# Non-identical Bernoulli slots; atomwise sample mean conditioned on count.
# At K=0 default 1/2. Exact risk versus the claimed mass bound.
cases = 0
for N in range(1, 7):
    for q in range(1, 8):
        p = F(q,8)
        for _ in range(4):
            means = [F(rng.randrange(9),8) for _ in range(N)]
            mean = sum(means)/N
            risk = F(0); mass = F(0)
            # state 0 = outside cell; 1 = inside, label zero; 2 = inside, label one
            for seq in product(range(3),repeat=N):
                pr = F(1)
                for i,s in enumerate(seq):
                    pr *= (1-p,p*(1-means[i]),p*means[i])[s]
                K = sum(s>0 for s in seq)
                value = F(sum(s==2 for s in seq), K) if K else F(1,2)
                risk += pr*(value-mean)**2
                mass += pr
            assert mass==1
            assert p*risk <= min(p,F(1,N+1))
            cases+=1
print('Exact atomwise risk checks:',cases)
# Enumerate every sign vector for small staircases, including extreme heterogeneity.
shape_cases = 0; edge_cases = 0
for L in range(1,10):
    for k in range(1,min(5,L)+1):
        sizes=[L//k+(i<L%k) for i in range(k)]
        w=[F(s,L) for s in sizes]
        assert sum(w)==1 and all(F(1,2*k)<=x<=F(2,k) for x in w)
        for tau,V in [(F(1),F(2)),(F(1,8),F(1,2)),(F(1,100),F(1,100)),(F(0),F(1))]:
            h=min(tau,V/k,F(1,k))/32
            base=[F(1,2)+(2*i-k+1)*h for i in range(k)]
            for bits in product((-1,1),repeat=k):
                g=[b+s*h for b,s in zip(base,bits)]
                assert all(F(1,4)<=x<=F(3,4) for x in g)
                assert all(a<=b for a,b in zip(g,g[1:]))
                delta=[s*h for s in bits]
                assert max(map(abs,delta))<=tau
                assert sum(abs(b-a) for a,b in zip(delta,delta[1:]))<=2*k*h
                assert sum(abs(b-a) for a,b in zip(delta,delta[1:]))<=V
                shape_cases+=1
                for i in range(k):
                    z=base[i]-bits[i]*h
                    chi=w[i]*(g[i]-z)**2/(z*(1-z))
                    assert chi<=F(64,3)*w[i]*h*h
                    edge_cases+=1
print('Exact staircase checks:',shape_cases,'; exact one-observation chi-square checks:',edge_cases)
# Rate comparisons and testing constants (floating-point algebra checks).
count=0
for _ in range(20000):
    m=rng.randrange(1,100000); n=rng.randrange(1,100000); L=rng.randrange(1,100000)
    N=m*n; V=0 if rng.randrange(8)==0 else 2*10**(-rng.uniform(0,6)); tau=0 if rng.randrange(8)==0 else 10**(-rng.uniform(0,6))
    A=min(L/N,N**(-2/3)); B=min(tau*tau,1/n); q=min(V*V,(V/n)**(2/3)); C=min(tau*tau,q,L/n)
    loc=min(tau*tau,1/n+q,L/n)
    assert loc<=B+C+1e-15 and B+C<=2*loc+1e-15
    k=min(L,max(1,floor(N**(1/3)))); h=sqrt(k/N)/32
    assert k*h<=1/32+1e-12 and h*h*1024>=A/2-1e-15
    assert 2*N/k*(64/3)*h*h<=1/20
    if V>0:
        t=(n*V*V)**(1/3); k=min(L,max(1,floor(t))); h=min(tau,V/k,sqrt(k/n))/32
        assert 2*k*h<=V and k*h<=1/16
        assert h*h*1024>=C/2-1e-15
        assert 2*n/k*(64/3)*h*h<=1/20
    count+=1
print('Rate, block-count, saturation and testing-constant checks:',count)
# Ordered blocks for arbitrary unequal masses, effective dimension D=floor(1/p_max).
partitions=0
for _ in range(500):
    L=rng.randrange(1,65)
    v=[rng.randrange(1,101) for i in range(L)]
    w=[F(x,sum(v)) for x in v]; d=int(1/max(w))
    k=rng.randrange(1,d+1); masses=[F(0)]*k; s=F(0)
    for p in w:
        b=int(k*s); masses[b]+=p; s+=p
    assert s==1 and all(0<x<=F(2,k) for x in masses)
    partitions+=1
print('Exact unequal-mass ordered partition checks:',partitions)
print('All checks passed.')
