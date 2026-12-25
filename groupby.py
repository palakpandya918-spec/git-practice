import pandas as pd

employees = pd.DataFrame({
    "emp_id": [11, 12, 13],
    "name": ["Rahul", "Priya", "Amit"],
    "dept_id":[1,2,3],
    "salary":[2400,4300,2300]
})
department={
    "dept_id":[1,2],
    "dept_name":["python","HR"]

}
df=pd.DataFrame(department)
print(employees.groupby("dept_id")["salary"].mean(),"mean")
print(employees.groupby("dept_id")["salary"].sum(),"sum")
print(employees.groupby("dept_id")["salary"].min(),"min")
print(employees.groupby("dept_id")["salary"].max(),"max")



# PS F:\pythonFundamentals\day3> python groupby.py
# dept_id
# 1    2400.0
# 2    4300.0
# 3    2300.0
# Name: salary, dtype: float64
# dept_id
# 1    2400
# 2    4300
# 3    2300
# Name: salary, dtype: int64
# dept_id
# 1    2400
# 2    4300
# 3    2300
# Name: salary, dtype: int64
# dept_id
# 1    2400
# 2    4300
# 3    2300
# Name: salary, dtype: int64
# PS F:\pythonFundamentals\day3> 