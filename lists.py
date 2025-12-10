# three methods to insert in list append() insert() extend()
# --> Append () 
# this is used to add ele in last and only one ele can added 
# Usage: list_name.append(ele)
names = ["abc","xyzp","rstuv","skdjflk"]
leng = []
for i in names:
       leng.append(i[0])
print(leng)
nums = [3,4,6,89,76,108]
leng = []
for i in range (len(nums)):
    if(nums[i]%2!=0):
        leng.append(nums[i])
print(leng)
import random  
a,b = map(int,input().split())
n = int(input())
leng = []
for i in range(n):
    leng.append(random.randint(a,b))
print(leng)
import random
names = ['chiru','balayya','sampu','praboss','bhAAi','rc','Zooka','Kalyan babu','Jai babu','Jagan mavaya']
n = int(input())
leng =  []
for i in range(n):
    leng.append(random.choice(names))
print(leng)
ages = [3,39,74,79,59,19,28,21,98,60,61,56,74,16,61,13,81,17,8,9,82,43]
bhAAi_fans = [harsha]
teen = []
middle_age = []
old = []
for i in ages:
    if i < 13:
        bhAAi_fans.append(i)
    elif i>=13 and i<=19:
        teen.append(i)
    elif i>=20 and i<50:
        middle_age.append(i)
    else:
        old.append(i)
print("bhAAi Fans:",bhAAi_fans)
print("Teen aged:",teen)
print("Middle aged:",middle_age)
print("Old aged:",old)
# -->Insert()
#  value at a specific position in the list
x = [10,20,30,40]
x.insert(2,50)
print(x)


     



