import seaborn as sns 
import matplotlib.pyplot as plt
data=sns.load_dataset('tips')
sns.scatterplot(x='day',y='total_bill',data=data)
plt.title("Distribution of Total bill by Day")

plt.show()