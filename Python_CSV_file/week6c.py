# 	DataFrame[‘column_name’]condition
# 	DataFrame[‘column_name’].apply(lambda arguments : expression)
import pandas as pd 
marks = [75, 98, 13, 42, 6]
students = ["Ravi", "Raju", "Ramu", "Geetha", "Anjali"] 
df = pd.DataFrame({'students': students, 'marks': marks})
df['Pass'] = df['marks'] >= 36
df['grade'] = df['marks'].apply(lambda x: 'O' if x > 90 else ('S' if x > 80 else ('A' if x > 70 else ('B' if x > 60 else ('C' if x > 50 else ('D' if x > 35 else 'F'))))))
print(df)