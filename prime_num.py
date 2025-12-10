# v = int(input())
# flag = 0
# for i in range(2,v):
#          if v%i==0:
#               flag=1
#               break
# if flag==0:
#          print("Prime")
# else:
#          print("Not a prime")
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
      if i == 1:
           print("1 is Neither Prime nor Composite")
      elif prime(i) == 1:
            print(i,"is a Prime Number")
      else:
           print(i,"is not a Prime Number")