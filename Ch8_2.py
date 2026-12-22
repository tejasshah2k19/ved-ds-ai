import pandas as pd 

#excel multiple sheets 
#ExcelWriter()

data = {
    "Name":["Ram","Shyam","Sita","Ganshyam","Radha"],
    "Marks":[85,82,32,78,25]
}

df = pd.DataFrame(data)

passed = df[df["Marks"] >= 35 ]
failed = df[df["Marks"] < 35  ]


with pd.ExcelWriter("StudentReport.xlsx") as writer :
    df.to_excel(writer,sheet_name="All Students",index=False)
    passed.to_excel(writer,sheet_name="Passed",index=False)
    failed.to_excel(writer,sheet_name="Failed",index=False)
    
#large size
#csv
i = 1  

with pd.ExcelWriter("AllSymbols.xlsx") as writer:
    for part_dat in pd.read_csv("symbol2.csv",chunksize=3):
        print(part_dat.head(3))
        part_dat.to_excel(writer,sheet_name="symbol_"+str(i),index=False)
        i=i+1