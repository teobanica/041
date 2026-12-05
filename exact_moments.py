"""Independent exact checks of E(rho_1(T)^k), for k=1,2,3.

T_j has law Bin(2s,1/2)-s. The computation conditions on the
normalized column types of a k by a sign matrix. No quadrature is used.
Only the standard library is required. These finite checks supplement,
and do not prove, the uniform moment estimate in the paper.
"""
from fractions import Fraction
from math import comb, factorial, log, exp
from itertools import permutations
from pathlib import Path
import json


def moment(k, a, s):
    if k == 1:
        return Fraction(comb(2*a*s, a*s), 4**(a*s))
    if k == 2:
        numerator = sum(comb(a,j)*comb(2*s*j,s*j)
                        *comb(2*s*(a-j),s*(a-j)) for j in range(a+1))
        return Fraction(numerator, 2**a*4**(a*s))
    assert k == 3
    numerator = 0
    for b in range(a+1):
        for c in range(b,a-b+1):
            for d in range(c,a-b-c+1):
                e = a-b-c-d
                ns=(b,c,d,e)
                if e<d:
                    continue
                mult = factorial(a)
                for n in ns:
                    mult //= factorial(n)
                # Dividing factorials successively is exact here because
                # every intermediate denominator divides a!.
                mult *= len(set(permutations(ns)))
                tables = [[comb(2*s*n,s*n+t) for t in range(s*b+1)]
                          for n in ns]
                inner = 1
                for tab in tables:
                    inner *= tab[0]
                for t in range(1,s*b+1):
                    term = 2
                    for tab in tables:
                        term *= tab[t]
                    inner += term
                numerator += mult*inner
    return Fraction(numerator, 4**((s+1)*a))


if __name__ == '__main__':
    cases=[(1,4,8),(1,8,64),(2,4,16),(2,6,16),(2,8,16),
           (2,8,64),(2,8,256),(2,16,64),(2,32,16),
           (3,6,16),(3,9,16),(3,12,16),(3,12,36),(3,24,16)]
    out=[]
    for k,a,s in cases:
        value=moment(k,a,s)
        scaled=exp((k/2)*log(a*s)+log(value.numerator)-log(value.denominator))
        row=dict(k=k,a=a,s=s,numerator=str(value.numerator),
                 denominator=str(value.denominator),scaled_moment=scaled)
        out.append(row)
        print(k,a,s,f'{scaled:.12f}',flush=True)
    Path(__file__).with_name('exact_moments.json').write_text(
        json.dumps(out,indent=2)+'\n')
