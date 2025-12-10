import csv
f = open("data(1).csv","r")
r = csv.reader(f)
lst = list(r)
titles = lst.pop(0)
zero = []
total = {}
for i in lst:
    
    max(sum(map(int, i[13:16])))
    if(i[titles.index("hr_c")] == '0'):
        zero.append(i[titles.index("name")])
# print(zero)
# print(total)
print(total)