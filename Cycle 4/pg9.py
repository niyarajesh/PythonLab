def summ(*a):
        """hello"""
        s=0 
        for i in a :
                s=s+i
        return s
print("1+2+3=",summ(1,2,3))
print("1+2+3+4=",summ(1,2,3,4))
print(summ.__doc__)
