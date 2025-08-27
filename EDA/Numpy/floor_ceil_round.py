#floor function

import numpy as np
a=np.array([[3.5,1.5,6.9,4.6],[6.4,2.1,1.3,4.3],[7.7,8.8,4.4,6.6],[5.5,9.8,2.2,4.5]])
print(a)
print("*********************")
b=np.floor(a)                       # removes decimal part from array a
print(b)                            
print("*********************")

#ceil function
print(a)
print("*********************")
c=np.ceil(a)                        # it maps to the next value of the decimal
print(c)
print("*********************")

#round function
print(a)
print("*********************")
d=np.round(a)                      # IT MAPS TO THE ROUND OF VALUE OF DECIMAL
print(d)                           # IN .5 CASES FOR ODD VALUE-- IT MAPS TO THE NEXT HIGHEST VALUE
                                   #                EVEN VALUE-- IT MAPS TO THE LOWEST NEXT VALUE



                ##VIDEO TO BE CONT FROM ----1:23:00