
def prime(v):
    flag=0
    for i in range(2,v):
         if v%i==0:
              flag=1
              break
    if flag==0:
         return True
    else:
         return False
           
n,m = map(int,input().split())
count = 0
for i in range (n,m+1):
     if prime(i) == 1:
          count+=1
print("Count:",count)