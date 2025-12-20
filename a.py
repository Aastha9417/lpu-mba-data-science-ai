import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Salary distribution by Department
df_comp = pd.read_csv(r'C:\Users\AASHTHA\Desktop\company.csv')
sns.violinplot(x='Department', y='Salary', data=df_comp)
plt.title("Salary Distribution by Department")
plt.show()
