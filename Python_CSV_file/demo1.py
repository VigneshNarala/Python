import csv
f = open("marks.csv","r")
r = csv.reader(f)
lst = list(r)
titles = lst.pop(0)
toppers = {}

for i in lst:
    total = sum(map(int, i[1:]))
    # print(total)
    if  total >= 300:
        toppers[i[0]] = total
print(sorted(toppers))