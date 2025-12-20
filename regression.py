
import pandas as pd,statsmodels.api as sm
df = pd.read_csv('creditriskdata - Copy.csv')
 
x=sm.add_constant(df.select_dtypes('number').drop(columns="loan_amnt"))
y=df["loan_amnt"]
print(sm.OLS(x,y,missing="drop").fit().params)