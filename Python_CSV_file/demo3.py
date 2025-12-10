import csv
f = open("output.csv","w",newline="")
w = csv.writer(f)
titles = ["names","brach","college"]
records = [["Veeru","AIML","AEC"],["Soumith","AIML","AEC"],["Vignesh","DS","AEC"]]
w.writerow(titles)
w.writerow(records)
f.close()