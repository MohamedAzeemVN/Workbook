import pandas as pd
import numpy as np

df=pd.read_csv(r"C:\Users\Jazeel\Downloads\sample.txt",sep="\t",header=None)
print(df)
df.columns=["ID","FNAME","LNAME","AGE","PHNO","LOC"]
print(df)
print("*"*100)

print(df.shape,df.size)
print(df.dtypes)
print("*"*100)

print(df["FNAME"])
print(df[["FNAME","LNAME"]])
print("*"*100)

df1=df[["FNAME","LNAME","AGE","PHNO"]]
print(df1)
print("*"*100)
print("*"*100)

#to print first 2 data with fnmae,lname,age,phno
print(df1.head(2))
print("*"*100)


# loc funtion--- used to collect data based on certain condition
# syntax
# new_df_name=old_df.loc[df[col_name]condition]

#to collect data of age above25
df2=df.loc[df['AGE']>25]
print(df2)
print("*"*100)

#collect fname,lname and age of age>22

df3=df.loc[df['AGE']>22] [['FNAME','LNAME','AGE']]
print(df3)
print("*"*100)
print("*"*100)


#age=28,fname,lname,age,loc
df4=df.loc[df['AGE']==28] [['FNAME','LNAME','AGE','LOC']]
print(df4)
print("*"*100)

#chennai loc, fname,lname,age,phno
df5=df.loc[df['LOC']=="Chennai"] [["FNAME","LNAME","AGE","PHNO"]]
print(df5)
print("*"*100)

#age above 22 and place chennai, fname,lname,age,phno
df6=df.loc[ (df['LOC']=="Chennai") & (df['AGE']>22) ] [['FNAME','LNAME','AGE','PHNO']]
print(df6)