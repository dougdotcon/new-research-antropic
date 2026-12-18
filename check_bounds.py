"""Independent numerical check using SciPy and HiGHS."""
from scipy.optimize import linprog
from identification import rows


def check():
    # Variables are hypothetical true positive counts in groups 5, 8, 9, 15.
    objectives = {'8_vs_5':[-1/15,1/4,0,0],
                  'long_vs_5':[-1/15,1/9,1/9,1/9],
                  '8_vs_other_long':[0,1/4,-1/5,-1/5]}
    checks=0
    for name,k,lo,hi,*_ in rows():
        for sign,target in ((1,lo),(-1,hi)):
            result=linprog([sign*x for x in objectives[name]],
                           A_ub=[[1,-1,-1,-1]],b_ub=[k-9],
                           bounds=[(0,15),(0,4),(0,4),(0,1)],method='highs')
            if not result.success or abs(sign*result.fun-float(target))>1e-10:
                raise ArithmeticError((name,k,sign,result.message))
            checks+=1
    print(f'HiGHS verified {checks} bounds.')


if __name__=='__main__':
    check()
