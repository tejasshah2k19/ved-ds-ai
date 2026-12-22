import pandas as pd 


data = {
    "Name":["Ram","Shyam","Gamshyam","Sita","Shakuni"],
    "Marks":[85,90,65,70,21]
}

#add 5 grace to every one 
#calucualte grade based on marks
#convert all student name in uppercase 
#find who is pass / fail 


#map() 


#apply()


#convert all student name in uppercase 
df = pd.DataFrame(data)

print(df)
df["Name"] = df["Name"].map(lambda x : x.upper())
print(df)


df["Result"] = df["Marks"]



 
df["Result"] = df["Marks"].map(
    lambda x: "A" if x >= 75
    else
    "B" if x >= 35 
    else 
    "F"
)


print(df)

grade_info ={
    "A":"Excellence"  ,
    "B" : "Good",
    "F" : "Fail" 
}


df["GradeInfo"] =df["Result"].map(grade_info)

print(df)


marks  = df["Marks"]

print(marks)

marks  = marks.apply(lambda x: x+5)

print(marks)
