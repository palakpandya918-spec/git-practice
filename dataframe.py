#import pandas as pd
#data={
#   "name":["palak","hitart","amit"],
#   "age":[22,26,78],
#    "salary":[2300,45000,160000]
#}
#
#a=pd.DataFrame(data)
#result=a[a["salary"]>100000]
#print(a)
#print(result)
#print(a.head(2))
import pandas as pd

data = {
    "name": ["Rahul", "Priya", "Amit", "Neha", "Jay"],
    "department": ["Python", "HR", "Java", "Python", "HR"],
    "salary": [25000, 30000, 28000, 35000, 32000],
    "age": [22, 25, 24, 23, 26]
}
print("***display all the employees***")
a=pd.DataFrame(data)
print(a)
print("@@@gives top 2 records@@@")
print(a.head(2))
print("~~~~gives last records 2~~~~")
print(a.tail(2))
print("++records for the employees salary >30000++")
c=a[a["salary"]>30000]
print(c)
print("===display name and department columns only===")
print(a[["name","department"]])
print("this i have writtent to test pull")
