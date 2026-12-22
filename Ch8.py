import pandas as pd 


#csv excel file handling 


#read_csv()
#read_excel()

#to_csv()
#to_excel()

#ExcelWriter()


#pip install pandas
#pin install openpyxl


# df = pd.read_csv("pandas_student_performance_dataset.csv")
# print(df)


# df = pd.read_csv("pandas_student_performance_dataset.csv",nrows=5)
# print(df)



# df = pd.read_csv("pandas_student_performance_dataset.csv",usecols=["Name","Course"])
# print(df)


# df = pd.read_csv("pandas_student_performance_dataset.csv",usecols=["Name","Course"],nrows=5)
# print(df)




# df = pd.read_csv("pandas_student_performance_dataset.csv",nrows=5)
# print(df)


# df = pd.read_csv("pandas_student_performance_dataset.csv",nrows=5,index_col="Student_ID")
# print(df)


# df = pd.read_csv("pandas_student_performance_dataset.csv",nrows=15,skiprows=[1,3,5,9])
# print(df)


# df = pd.read_csv("pandas_student_performance_dataset.csv",nrows=5,header=None,names=["A","B","C","D","E","F"])
# print(df.loc['101'])


# df = pd.read_csv("student_space.csv",sep="$")
# print(df)

# df = pd.read_csv("student_space.csv",sep="$",dtype={"Name":str,"Test_Marks":float})
# print(df)

# df = pd.read_csv("student_space.csv",sep="$",dtype={"Name":str,"Test_Marks":float},na_values=["NoT AVL"])
# print(df)

# df = pd.read_csv("symbols1.csv")
# print(df) 

#read excel 

# df = pd.read_excel("market.xlsx")
# print(df)


# df = pd.read_excel("market.xlsx",sheet_name=0)
# print(df)


# df = pd.read_excel("market.xlsx",sheet_name="Symbols")
# print(df)


df = pd.read_excel("market.xlsx",sheet_name="Symbols")
print(df)

df = df.iloc[::, [0,1]]
print(df)

# df.to_csv("symbol2.csv")
df.to_csv("symbol2.csv",index=False)

