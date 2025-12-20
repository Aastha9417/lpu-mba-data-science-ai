# import numpy as np
# import pandas as pd
# df=pd.read_csv('creditriskdata - Copy.csv')
# num=df.select_dtypes(include=[np.number])
# d=num.describe()
# print(d)
import numpy as np
import pandas as pd


df = pd.read_csv('creditriskdata - Copy.csv')

num = df.select_dtypes(include=[np.number])

num = num * 10
df[num.columns] = num
d = num.describe()
print(d)
