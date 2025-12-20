# import subprocess, sys
# for pkg in ['pandas','scikit-learn']:
#   try:
#     __import__(pkg.replace('-','_'))
#   except ImportError:
#     subprocess.check_call([sys.executable,"-m","pip","install",pkg])

# import pandas as pd
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import classification_report
# import matplotlib.pyplot as plt
# df=pd.read_csv('creditriskdata.csv')
# num_df = df.select_dtypes(include='number')
# target=df["loan_status"]if "loan_status"in df.columns else df.iloc[:,1]
# x=num_df.drop(columns=["loan_status"],error="ignore")
# X_train,X_test,Y_train,Y_test=train_test_split(x,target,test_size=0.3,random_state=42)
# model=DecisionTreeClassifier(random_state=0)
# model.fit(X_train,Y_train)

# print("=== CLASSIFICATION REPORT===")
# print(classification_report(Y_test,model.predict(X_test)))

# plt.figure(figsize=(12,6))
# plot_tree(model,feature_names=X_columns, class_names= [str(c) for c in sorted (target.unique())],filled=True,rounded=True,fontsize=8)
# plt.show()
import subprocess, sys
for pkg in ['pandas','scikit-learn']:
    try:
        __import__(pkg.replace('-','_'))
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('creditriskdata.csv')

# Select only numeric columns
num_df = df.select_dtypes(include='number')

# Target column
target = df["loan_status"] if "loan_status" in df.columns else df.iloc[:, 1]

# Features
x = num_df.drop(columns=["loan_status"], errors="ignore")

# Train-test split
X_train, X_test, Y_train, Y_test = train_test_split(x, target, test_size=0.3, random_state=42)

# Model
model = DecisionTreeClassifier(random_state=0)
model.fit(X_train, Y_train)

# Classification report
print("=== CLASSIFICATION REPORT ===")
print(classification_report(Y_test, model.predict(X_test)))

# Plot decision tree
plt.figure(figsize=(12, 6))
plot_tree(
    model,
    feature_names=x.columns,
    class_names=[str(c) for c in sorted(target.unique())],
    filled=True,
    rounded=True,
    fontsize=8
)
plt.show()
