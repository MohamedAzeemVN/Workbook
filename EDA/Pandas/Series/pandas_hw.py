import numpy as np
import pandas as pd

#create two series and perform addition,subtraction, multiplication and division

a=pd.Series(np.arange(10,20,2))
b=pd.Series(np.arange(1,10,2))
print(a)
print(b)

print("*"*100)
print(np.add(a,b))
print("*"*100)
print(np.subtract(a,b))
print("*"*100)
print(np.multiply(a,b))
print("*"*100)
print(np.divide(a,b))