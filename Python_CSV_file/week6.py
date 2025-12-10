# Dataframe is two-dimensional array with labelled are row-index and column-index
# Syntax: pandas.DataFrame(data,index,columns,dtype) 
import pandas as pd
x = pd.DataFrame({"A":[1,2,3],"B":[4,5,6],"C":[7,8,9]},index = ['X','Y','Z'])
print(x)
