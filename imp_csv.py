import pandas as pd
nsl_train=pd.read_csv(r'C:\Users\AZam\OneDrive - Higher Education Commission\FYP\DATASETS\NSL_KDD_Train.csv')
nsl_test = pd.read_csv(r'C:\Users\AZam\OneDrive - Higher Education Commission\FYP\DATASETS\NSL_KDD_Test.csv')
#print(x)
print("\nColumn Names:\n", nsl_train.columns)
print("\nData Types:\n", nsl_train.dtypes)
print("\nFirst 10 Rows:\n", nsl_train.head(10))

print("\nColumn Names:\n", nsl_test.columns)
print("\nData Types:\n", nsl_test.dtypes)
print("\nFirst 10 Rows:\n", nsl_test.head(10))
