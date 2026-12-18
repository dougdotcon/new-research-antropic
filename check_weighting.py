"""Verify the weighted KL calculations with the entropy identity."""
import numpy as np
from scipy.special import entr
from weighting import GROUPS, models, cases, loss, weights


def verify():
    p=np.array([[t[g] for g in GROUPS] for _,t in cases()])
    alpha=np.linspace(0,1,101)[:,None]
    w=(1-alpha)*np.array([15,4,4,1])/24+alpha/4
    def h(x):
        return (entr(x)+entr(1-x))/np.log(2)
    base=w@h(p).T
    count=0
    for blocks in models(GROUPS):
        estimate=-base.copy()
        for b in blocks:
            indices=[GROUPS.index(g) for g in b]
            mass=w[:,indices].sum(axis=1,keepdims=True)
            q=(w[:,indices]@p[:,indices].T)/mass
            estimate+=mass*h(np.clip(q,0,1))
        actual=np.array([[loss(t,blocks,weights(i/100)) for _,t in cases()] for i in range(101)])
        np.testing.assert_allclose(actual,estimate,atol=1e-12,rtol=0)
        count+=actual.size
    print(f'Checked {count} losses via conditional entropy.')


if __name__=='__main__':
    verify()
