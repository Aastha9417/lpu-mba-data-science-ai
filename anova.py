import pandas as pd,statsmodels.api as sm ,statsmodels.formula.api as smf
df = pd.read_csv('creditriskdata - Copy.csv')
print (sm.stats.anova_lm (smf.ols('loan_amnt ~C(loan_status)',df). fit()))