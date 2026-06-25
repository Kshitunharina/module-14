import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Dataset
data = pd.read_csv("Bestsellers with categories.csv")

# ==========================
# 1. Check Null Values
# ==========================

print("Null Values:")
print(data.isnull().sum())

# ==========================
# 2. Handle Missing Values
# ==========================

# Fill missing values only if present
data["User Rating"] = data["User Rating"].fillna(data["User Rating"].mean())
data["Price"] = data["Price"].fillna(data["Price"].mean())

# ==========================
# 3. Variance and Standard Deviation
# ==========================

print("\n----- User Rating -----")
print("Variance :", data["User Rating"].var())
print("Standard Deviation :", data["User Rating"].std())

print("\n----- Price -----")
print("Variance :", data["Price"].var())
print("Standard Deviation :", data["Price"].std())

# ==========================
# 4. Histogram for User Rating
# ==========================

bins_rating = np.arange(3.0, 5.1, 0.1)

plt.figure(figsize=(8,5))
plt.hist(
    data["User Rating"],
    bins=bins_rating,
    edgecolor="black",
    color="skyblue"
)
plt.xlabel("User Rating")
plt.ylabel("Number of Books")
plt.title("Distribution of User Rating")
plt.xticks(bins_rating, rotation=45)
plt.show()

# ==========================
# 5. Histogram for Price
# ==========================

bins_price = np.arange(0, 110, 5)

plt.figure(figsize=(8,5))
plt.hist(
    data["Price"],
    bins=bins_price,
    edgecolor="black",
    color="green"
)
plt.xlabel("Price")
plt.ylabel("Number of Books")
plt.title("Distribution of Price")
plt.xticks(bins_price, rotation=45)
plt.show()