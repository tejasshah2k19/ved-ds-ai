#groupBy , aggregate 

import pandas as pd

data = {
    'Name': ['Amit', 'Raj', 'Priya', 'Neha', 'Karan',
             'Jay', 'Pooja', 'Rahul', 'Meera', 'Dev',"xeroz"],
    'Department': ['IT', 'HR', 'IT', 'HR', 'Sales',
                   'IT', 'Sales', 'HR', 'IT', 'Sales',"HR"],
    'Salary': [50000, 30000, 60000, 35000, 40000,
               55000, 45000, 32000, 65000, 42000,None],
    'Experience': [3, 2, 5, 3, 2, 4, 3, 1, 6, 2,3],
    "City":["Surat","Ahmedabad","HMT","GNR","Surat","Ahmedabad","HMT","GNR","Surat","Ahmedabad","HMT"]
}

df = pd.DataFrame(data)
print(df)


#groupBy

r = df.groupby("Department")
print(r)


dept_sum = df.groupby("Department")["Salary"].sum()
print(dept_sum)


dept_avg = df.groupby("Department")["Salary"].mean()
print(dept_avg)

#count() ->  does not count null values - work on given column  
#size()  ->  row wise count - include null values 

dept_count = df.groupby("Department")["Salary"].count()
print(dept_count)

dept_size = df.groupby("Department")["Salary"].size()
print(dept_size)


#sum , min , max , mean , median , count , size 


#multiple calculation together 
dept_stats = df.groupby("Department")["Salary"].agg(["sum","mean","max","min"])

print(dept_stats)


#group by on multiple columns 
df2 = df.groupby(["Department","City"])["Salary"].sum()
print(df2)

#transform 
df["Dept_avg"] = df.groupby("Department")["Salary"].transform("mean")
print(df)

print("Display if salary > avg salary of dept")
print(df[df["Salary"] > df["Dept_avg"]])



#groupby condition -- filter 
#more than 3 employees department 
result = df.groupby("Department").filter( lambda x : len(x) > 3)

print(result)


