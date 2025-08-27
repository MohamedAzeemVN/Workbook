import pandas as pd
import numpy as np

df=pd.read_csv(r"C:\Users\Jazeel\Downloads\customer1.txt",sep=',',header=None)
df.columns=['id','fname','lname','age','prof','loc']
print(df)
print("*"*111)

print(df.head(10))
print("*"*111)

print(df.tail(10))
print("*"*111)

print(df.shape,"----",df.size)
print("*"*111)

####################################################################################################################
print(df.isna().sum())          #to find the sum of missing values in each columns
print("*"*111)

df1=df.fillna('India')          # To fill the missing data with a value we enter
print(df1.isna().sum())
print("*"*111)

print(df.iloc[4])               # it show the data of row index no 4
print("*"*111)

print(df.iloc[4:9:2])
print("*"*111)

print(df.iloc[::-1])
print("*"*111)
print(df.iloc[::100])
print("*"*111)
print(df.iloc[100::5])