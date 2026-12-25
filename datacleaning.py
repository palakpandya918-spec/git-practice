import pandas as pd
import numpy as np

data = {
    "name": ["Rahul", "Priya", "Amit", "Neha", "Rahul"],
    "department": ["Python", "HR", "Java", "Python", "Python"],
    "salary": [25000, 30000, np.nan, 35000, 25000],
    "age": [22, 25, 24, np.nan, 22]
}

df = pd.DataFrame(data)
print(df)
#d=df.isnull() this will find the missing value
#d=df.isnull().sum() this will find the missing value and count it
#print(d)
#d=df.drop_duplicates(data) find duplicate and remove it
#print(d)
#a=df.duplicated() find duplicate
#print(a)