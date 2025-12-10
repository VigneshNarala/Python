import csv
f = open("data(1).csv","r")
r = csv.reader(f)
lst = list(r)
titles = lst.pop(0)
f1 = open("AEC.csv","w",newline="")
w = csv.writer(f1)
w.writerow(titles)
#zero = []
for i in lst:
    if(i[titles.index("college")] == "ACET"):
        w.writerow(i)
#         zero.append(i[titles.index("name")])
#         zero.append(i[titles.index("roll_number")])
# print(zero)
f1.close()
f.close()