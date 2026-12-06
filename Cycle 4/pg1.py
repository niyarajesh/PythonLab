def fibonocci(n):
   if n<=1:
     return n
   
   else:
     return fibonocci(n-1) + fibonocci(n-2)

n=int(input("Enter number : "))

print("Fibonocci Series")
for i in range(n):
   print(fibonocci(i),end=" ")
print()
