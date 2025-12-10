n = int(input())
sum = 0
for i in range(0,n):
    r = n%10
    sum += r
    n//=10
print("Sum:",sum)