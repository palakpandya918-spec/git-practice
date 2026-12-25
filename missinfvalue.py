import pandas as pd
import numpy as np

employees = pd.DataFrame({
    "name": ["Rahul", "Priya", "Amit", "Neha", "Raj"],
    "dept_id": [1, 2, 1, 2, 3],
    "salary": [25000, 30000, 28000, np.nan, 35000]
})

departments = pd.DataFrame({
    "dept_id": [1, 2, 3],
    "department": ["Python", "HR", "Java"]
})
a=pd.merge(departments,employees,on="dept_id")
print(a)
result=employees.groupby("dept_id")["salary"].mean()
print(result)
b=employees.isnull().sum()
print(b)


# PS F:\pythonFundamentals\day3> python missinfvalue.py
#    dept_id department   name   salary
# 0        1     Python  Rahul  25000.0
# 1        1     Python   Amit  28000.0
# 2        2         HR  Priya  30000.0
# 3        2         HR   Neha      NaN
# 4        3       Java    Raj  35000.0
# dept_id
# 1    26500.0
# 2    30000.0
# 3    35000.0
# Name: salary, dtype: float64
# name       0
# dept_id    0
# salary     1
# dtype: int64
# PS F:\pythonFundamentals\day3> 