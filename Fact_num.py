def fact(n):
  if(n==1 or n==0):
    return 1
  else:
    return n*fact(n-1)
n = int(input())
print(fact(n))
x = 6.03421
print("%.2f"%x)