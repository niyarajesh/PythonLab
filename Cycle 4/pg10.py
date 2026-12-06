import math
def p(n,r):
        res=math.factorial(n)/math.factorial(n-r)
        print("permutation: ",res)
def c(n,r):
        res=math.factorial(n)/(math.factorial(r)*math.factorial(n-r))
        print("combination: ",res)

p(5,4)
c(15,7)
