# 	DataFrame[‘new_column’]=data
# 	DataFrame.insert(indexvalue,column,data)
import pandas as pd 
Words = ['Hey', 'Hi', 'Hello'] 
df = pd.DataFrame(Words) 
df.columns = ['Words']
df['Word Length'] = [len(x) for x in Words] 
print(df)