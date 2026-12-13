"""Original physical 30-card private-hand multiset weights."""
from math import comb
from functools import lru_cache
SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
@lru_cache(None)
def private_hands(size):
    result=[]
    def go(i,left,c,w):
        if i==10:
            if left==0:result.append((tuple(c),w))
            return
        for k in range(min(left,3)+1):
            go(i+1,left-k,c+[k],w*comb(3,k))
    go(0,size,[],1)
    assert sum(w for _,w in result)==comb(30,size)
    return tuple(result)
