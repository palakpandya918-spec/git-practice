import pandas as pd
import numpy as np
df=pd.read_csv("employees.csv")
print(df) 
b=df.head(2)
print(b)
df.to_csv("new_employees.csv",index=False)
print("csv file is updated succesfully")
