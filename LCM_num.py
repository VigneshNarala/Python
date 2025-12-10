n,m = map(int,input().split())
tem = n
temp = m
if max(n,m) % min(n,m) == 0:
    print(max(n,m))
else:
    i = 1
    j = 1
    while n!=m:
        if(n<m):
            i = i+1
            n = tem*i
        else:
            j = j+1
            m = temp*j
    print(n)