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

data["Price"] = data["Price"].fillna(data["Price"].mean())
data["User Rating"] = data["User Rating"].fillna(data["User Rating"].mean())

# ==========================
# 3. 10th Percentile of Price
# ==========================

price_10 = data["Price"].quantile(0.10)

print("\n10th Percentile of Price:")
print(price_10)

# ==========================
# 4. Quartiles and IQR of Price
# ==========================

Q1_price = data["Price"].quantile(0.25)
Q2_price = data["Price"].quantile(0.50)
Q3_price = data["Price"].quantile(0.75)

IQR_price = Q3_price - Q1_price

print("\n----- Price -----")
print("Q1 =", Q1_price)
print("Q2 =", Q2_price)
print("Q3 =", Q3_price)
print("IQR =", IQR_price)

# ==========================
# 5. Quartiles and IQR of User Rating
# ==========================

Q1_rating = data["User Rating"].quantile(0.25)
Q2_rating = data["User Rating"].quantile(0.50)
Q3_rating = data["User Rating"].quantile(0.75)

IQR_rating = Q3_rating - Q1_rating

print("\n----- User Rating -----")
print("Q1 =", Q1_rating)
print("Q2 =", Q2_rating)
print("Q3 =", Q3_rating)
print("IQR =", IQR_rating)

# ==========================
# 6. Boxplot for Price
# ==========================

plt.figure(figsize=(6, 4))
plt.boxplot(data["Price"])
plt.title("Boxplot of Price")
plt.ylabel("Price")
plt.show()

# ==========================
# 7. Boxplot for User Rating
# ==========================

plt.figure(figsize=(6, 4))
plt.boxplot(data["User Rating"])
plt.title("Boxplot of User Rating")
plt.ylabel("User Rating")
plt.show()