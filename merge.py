import pandas as pd

employees = pd.DataFrame({
    "emp_id": [11, 12, 13],
    "name": ["Rahul", "Priya", "Amit"],
    "dept_id":[1,2,3]
})
department={
    "dept_id":[1,2],
    "dept_name":["python","HR"]

}
df=pd.DataFrame(department)
#result=pd.merge(employees,df,on="dept_id") joins the data with the id dept_id
#print(result)

#result=pd.merge(employees,df,on="dept_id",how="left") left join with the table 
#print(result)

# PS F:\pythonFundamentals\day3> python merge.py
#    emp_id   name  dept_id dept_name
# 0      11  Rahul        1    python
# 1      12  Priya        2        HR
# 2      13   Amit        1    python
# PS F:\pythonFundamentals\day3> ^C
# PS F:\pythonFundamentals\day3> python merge.py
#    emp_id   name  dept_id dept_name
# 0      11  Rahul        1    python
# 1      12  Priya        2        HR
# 2      13   Amit        3       NaN
# PS F:\pythonFundamentals\day3> 