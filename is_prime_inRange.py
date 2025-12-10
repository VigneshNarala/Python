def is_prime(n):
    cnt = 0
    for i in range(1,n+1):
        if n%i == 0:
            cnt+=1
    if cnt == 2:
        return True
    else:
        return False
n,m = map(int,input().split())
print(len(list(filter(is_prime,range(n,m+1)))))