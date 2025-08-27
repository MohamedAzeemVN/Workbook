#5 studemt detials
#id,fname,lname,sub1,sub2,Sub3,loc
import pandas as pd

dic={'id':[10,5,25,15,35],'Fname':["Irfan","Arshad","Shaukath","Azeem","Sahla"],'Lname':["Mohamed","Azeez","Ali","Mohamed","Ibrahim"],
     'Maths':[33,60,57,85,90],'Physics':[43,62,59,69,96],'Computer':[70,45,63,87,74],'Loc':["Kozhikode","Kalamassery","Pookattupadi","Ernakulam","Aluva"]}
df=pd.DataFrame(dic)
print(df)