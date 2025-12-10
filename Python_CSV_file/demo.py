#open the csv file 
import csv
f = open("data.CSV","r")

# create a csv reader object
r = csv.reader(f)

# list of list 
data = list(r)
titles = data.pop(0)
# print(data)
for i in data:
    print(i[titles.index("Roll_no")])
# print(titles)
f.close()
