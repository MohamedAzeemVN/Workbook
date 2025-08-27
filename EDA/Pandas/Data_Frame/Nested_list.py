# create a nested list
import pandas as pd
import numpy as np
a=[[20,'Cole','Palmer',22,'Doctor',32000],
   [10,'Eden','Hazard',32,'Pro Tech',55000],
   [19,'Diago','Costa',35,'Psycartist',44000],
   [22,'Willian','Borges',34,'Barber',36000],
   [8,'Enzo','Fernandez',26,'Doctor',45000],
   [26,'John','Terry',29,'Advocate',98000],
   [3,'Cucu','Cucurella',24,'Model',50000]]

df=pd.DataFrame(a,columns=['id','Fname','Lname','Age','Prof','Salary'])
#print(df)
#df.columns=['id','Fname','Lname','Age','Prof','Salary']
print(df)
print("*"*100)
print(df.shape)
print(df.size)
print(df.ndim)
print(df.dtypes)                #in pandas, datatype string is called as "object"
print(type(df))
print("*"*100)
print(df.head())
print("*"*100)
print(df.head(3))
print("*"*100)
print(df.tail())
print("*"*100)
print(df.tail(2))
print("*"*100)

print(df.describe())                # IT ONLY DESCRIBE NUMERICAL VALUES Eg- DATATYPE INT & FLOAT
    #count--np of datas in dataset


print("*"*100)
df['Gender']=['M','M','M','M','M','M','M']                      #it adds an extra column gender and loc in th data set
df['Loc']=["Eng","Bel","Esp","Brz","Arg","Eng","Esp"]
print(df)
print("*"*100)


print(df.describe(include="O"))     # IT DESCRIBE STRING OR OBJECT DATATYPE
    #count--no of datas in the dataset
    #unique -- no of unique data in the dataet
    #top  -- most repeated values in each column from the dataset
    #freq -- no of repeated values in the data dataset from each column

print("*"*100)
print(df.describe(include='all'))      # IT DESCRIBE ALL DATATYPES.
print("*"*100)


#to drop a column
df1=df.drop(['Prof'],axis=1)
print(df1)

