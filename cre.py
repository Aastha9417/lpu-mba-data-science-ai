import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv(r'C:\Users\AASHTHA\Desktop\company.csv')

sns.violinplot(x='Department', y='Salary', data=df)

plt.title("Violin Plot of Salary Distribution by Department")
plt.xlabel("Department")
plt.ylabel("Salary")


plt.show()
