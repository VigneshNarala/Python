n = int(input())
sq1 = n*n
rev1 ,rev2 = 0,0
while  n!=0:
    r1 = n%10
    rev1 = rev1*10 + r1
    n //= 10
sq2 = rev1*rev1
while sq2!=0:
    r2 = sq2%10
    rev2 = rev2*10 + r2
    sq2 //= 10
if sq1 == rev2:
    print("True")
else:
    print("False")
