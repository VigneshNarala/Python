n = int(input())
cnt = 0
cnt = len(str(n))
tem,su = n,0
while(tem!=0):
    r = tem%10
    m = r**cnt
    su += m
    cnt -= 1
    tem//= 10
if su == n:
    print("True")
else:
    print("False")

