n = int(input())
i = 0
while(n!=0):
    r = n%10
    if r%2 == 0:
        print(r)
    n//=10