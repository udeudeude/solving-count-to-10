"""H100 exact contention model. NOT a playable strategy or a win prediction.

The H98 rescuer labels require complete physical hands and are UNAVAILABLE
to players. Here, counterfactually, only oracle-eligible seats attempt.
"""
from fractions import Fraction

H98_COUNTS={
    4:{1:9,2:32,3:6},
    5:{1:44,2:71,3:26,4:1},
    6:{1:39,2:117,3:17,4:1},
}

def success_probability(frequencies,q):
    q=Fraction(q)
    if (not 0<=q<=1 or not frequencies or
        any(not isinstance(k,int) or k<1 or not isinstance(n,int) or n<0
            for k,n in frequencies.items()) or not sum(frequencies.values())):
        raise ValueError("invalid probability or empirical frequencies")
    total=sum(frequencies.values())
    return sum((n*k*q*(1-q)**(k-1) for k,n in frequencies.items()),
               Fraction(0))/total

def derivative_numerator(frequencies,q):
    """Frequency-weighted derivative; common positive denominator omitted."""
    q=Fraction(q)
    return sum((n*k*(1-q)**(k-2)*(1-k*q) if k>=2 else n
                for k,n in frequencies.items()),Fraction(0))

def optimum(frequencies,iterations=96):
    """Bisection of the unique interior optimum for the THREE H98 mixtures.

    Callers must separately verify derivative uniqueness for other mixtures.
    """
    lo,hi=Fraction(0),Fraction(1)
    if derivative_numerator(frequencies,lo)<=0:
        return lo,success_probability(frequencies,lo)
    if derivative_numerator(frequencies,hi)>=0:
        return hi,success_probability(frequencies,hi)
    for _ in range(iterations):
        mid=(lo+hi)/2
        if derivative_numerator(frequencies,mid)>0:lo=mid
        else:hi=mid
    q=(lo+hi)/2
    return q,success_probability(frequencies,q)

def report():
    for players,freq in H98_COUNTS.items():
        q,p=optimum(freq)
        print("H100_ORACLE_CONTENTION",players,"N",sum(freq.values()),
              "q_opt",round(float(q),6),"P_opt",round(float(p),6),
              "P_half",round(float(success_probability(freq,Fraction(1,2))),6),
              "P_one_per_n",round(float(success_probability(freq,Fraction(1,players))),6),
              "P_public_single_nominee",
              round(sum(k*n for k,n in freq.items())/(players*sum(freq.values())),6))
if __name__=="__main__":report()
