import pandas as pd 
import seaborn as sns

penguins = sns.load_dataset("penguins")
sns.load_dataset("penguins")

print(penguins.head())

## loading the dataset done now the list no. of observatiosn /records of datframe 

print("Number of observations:",penguins.shape[0])
print("Number of attributes:",penguins.shape[1])

# shape[0] → number of rows
# shape[1] → number of columns

# Display attribute/column names
print("Attribute names:")
print(penguins.columns)

# Display row indexes
print("\nRow indexes:")
print(penguins.index)

# Display datatype of each attribute
print("\nData types:")
print(penguins.dtypes)