import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import skew

# ==========================
# 1. Load Dataset
# ==========================
data = pd.read_csv("Bestsellers with categories.csv")

# ==========================
# 2. Check Null Values
# ==========================
print("\nNull Values:")
print(data.isnull().sum())

# ==========================
# 3. Handle Missing Values
# ==========================
data["User Rating"] = data["User Rating"].fillna(data["User Rating"].mean())
data["Price"] = data["Price"].fillna(data["Price"].mean())
data["Reviews"] = data["Reviews"].fillna(data["Reviews"].mean())

# ==========================
# 4. Combine Categories (if needed)
# ==========================
# Genre already has 2 categories, so no need to merge
print("\nGenre categories:")
print(data["Genre"].value_counts())

# ==========================
# 5. Bin User Rating
# ==========================
def rating_category(x):
    if x >= 4.7:
        return "Excellent"
    else:
        return "Good"

data["Rating Category"] = data["User Rating"].apply(rating_category)

print("\nRating Category counts:")
print(data["Rating Category"].value_counts())

# ==========================
# 6. Skewness of Numerical Features
# ==========================
print("\nSkewness of numerical features:")

num_cols = ["User Rating", "Reviews", "Price"]

for col in num_cols:
    print(col, ":", skew(data[col]))

# ==========================
# 7. Association: User Rating vs Genre
# ==========================
print("\nAverage User Rating by Genre:")
print(data.groupby("Genre")["User Rating"].mean())

# ==========================
# 8. Association: User Rating vs Price
# ==========================
print("\nCorrelation between User Rating and Price:")
print(data["User Rating"].corr(data["Price"]))

# ==========================
# 9. Visualization (optional but useful)
# ==========================

# Boxplot: Rating vs Genre
plt.figure(figsize=(6,4))
data.boxplot(column="User Rating", by="Genre")
plt.title("User Rating vs Genre")
plt.suptitle("")
plt.show()

# Scatter plot: Rating vs Price
plt.figure(figsize=(6,4))
plt.scatter(data["Price"], data["User Rating"], alpha=0.5)
plt.xlabel("Price")
plt.ylabel("User Rating")
plt.title("User Rating vs Price")
plt.show()