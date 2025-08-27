# 20 elements ,convert into series

import numpy as np
import pandas as pd
a=np.arange(1,21)
b=pd.Series(a)
print(b)

print(b.head())             #to get top most value ,if no value in fun then it prints first 5 elements
print(b.head(7))            # we get top 7 values in the data.

print(b.tail())
print(b.tail(4))            # we get last 4 values in the data set


