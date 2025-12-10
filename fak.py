# lst = [0,-1,1,3,2]
# x = []
# for i in lst:
#     for j in range(i,len(lst)+1):
#         for k in range(i,j+1):
#             if i<j and j<k:
#                 if (lst[i]+lst[j]+lst[k]) == 0:
#                     x.append(lst)
# print(x)
n = int(input())
lst = list(map(int,input().split()))
su = 0
for i in range(0,n+1):
    if lst[i]%2==0:
     su=su+lst[i]
print(su)
