import numpy as np
import pandas as pd
a=pd.Series({'id':1,'fname':'Moh','lname':"Azeem",'age':30,'Place':"kaloor"},index=['id','fname','lname'])
print(a)


a=pd.Series([i for i in range(1,51,3)])
print(a)