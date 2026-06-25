import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler

# ==========================
# Load Dataset
# ==========================

data = pd.read_csv("Bestsellers with categories.csv")

# ==========================
# 1. Check Null Values
# ==========================

print("Null Values:")
print(data.isnull().sum())

# ==========================
# 2. Handle Missing Values
# ==========================

data.fillna(method='ffill', inplace=True)

# ==========================
# 3. Frequency of Genre
# ==========================

print("\nFrequency of Genre:")
print(data["Genre"].value_counts())

# ==========================
# 4. Median (Mode) of Genre
# ==========================
# Genre is a categorical feature.
# Median is not meaningful for categorical data.
# Usually we find the Mode (most frequent category).

print("\nMost Frequent Genre (Mode):")
print(data["Genre"].mode()[0])

# ==========================
# 5. Bar Chart for Genre
# ==========================

genre_freq = data["Genre"].value_counts()

plt.figure(figsize=(6,4))
genre_freq.plot(kind='bar', color=['skyblue','orange'])
plt.title("Genre Frequency")
plt.xlabel("Genre")
plt.ylabel("Count")
plt.show()

# ==========================
# 6. Pie Chart for Genre
# ==========================

plt.figure(figsize=(6,6))
genre_freq.plot(
    kind='pie',
    autopct='%1.1f%%'
)
plt.title("Genre Distribution")
plt.ylabel("")
plt.show()

# ==========================
# 7. Numerical Features DataFrame
# ==========================

num_df = data.select_dtypes(include=['int64', 'float64'])

print("\nNumerical Features:")
print(num_df.columns)

# ==========================
# 8. Boxplot of Numerical Features
# ==========================

plt.figure(figsize=(10,6))
num_df.boxplot()
plt.title("Boxplot of Numerical Features")
plt.xticks(rotation=45)
plt.show()

# ==========================
# 9. Normalization
# ==========================

scaler = MinMaxScaler()

normalized_data = pd.DataFrame(
    scaler.fit_transform(num_df),
    columns=num_df.columns
)

print("\nNormalized Data:")
print(normalized_data.head())