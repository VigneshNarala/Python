n,m = map(int,input().split())
su,s = 0,0
for i in range (1,n):
    if(n%i == 0):
        su += i
for j in range (1,m):
    if(m%j == 0):
       s += j
if su == m and s == n:
    print("Yes")
else:
    print("No")
