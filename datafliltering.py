import pandas as pd

data = {
    "name": ["Rahul", "Priya", "Amit", "Neha", "Jay"],
    "department": ["Python", "HR", "Java", "Python", "HR"],
    "salary": [25000, 30000, 28000, 35000, 32000],
    "age": [22, 25, 24, 23, 26]
}

df = pd.DataFrame(data)
print(df)
#print(df[df["salary"]>30000])
#print(df[df["department"]=="Python"])
#print(df[(df["salary"]>30000)&(df["age"]>25)])
