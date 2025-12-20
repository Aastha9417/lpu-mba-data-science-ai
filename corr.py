import numpy as np
import pandas as pd
df = pd.read_csv('creditriskdata - Copy.csv')
 
corr=df.corr(numeric_only=True).round(2)
print(corr.to_string())
