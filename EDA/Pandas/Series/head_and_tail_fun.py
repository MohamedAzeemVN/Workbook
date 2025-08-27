#10 to 50 ,convert into sereis
    # 1st 10 elements to be printer
    # last 3 elements to be printed

import pandas as pd
import numpy as np
a=pd.Series(np.arange(10,51))
print(a.head(10))
print(a.tail(3))

