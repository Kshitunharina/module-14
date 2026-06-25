# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Import dataset
data = pd.read_csv('Titanic Dataset.csv')

# Show first 5 rows
print(data.head(5))

# Check datatypes
print("\nData Types:")
print(data.dtypes)

# Check null values
print("\nNull Values:")
print(data.isnull().sum())