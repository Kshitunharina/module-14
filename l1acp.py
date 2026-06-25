import pandas as pd

# Load Dataset
data = pd.read_csv("Bestsellers with categories.csv")

# ==========================
# 1. Identify Variable Types
# ==========================

print("Categorical Features:")
print(["Name", "Author", "Genre"])

print("\nQuantitative Features:")
print(["User Rating", "Reviews", "Price", "Year"])

# ==========================
# 2. Check Null Values
# ==========================

print("\nNull Values:")
print(data.isnull().sum())

# ==========================
# 3. Handle Missing Values
# ==========================

# Fill missing values (if any) with mean
data["User Rating"].fillna(data["User Rating"].mean(), inplace=True)
data["Reviews"].fillna(data["Reviews"].mean(), inplace=True)
data["Price"].fillna(data["Price"].mean(), inplace=True)
data["Year"].fillna(data["Year"].mean(), inplace=True)

# ==========================
# 4. User Rating Statistics
# ==========================

print("\n----- User Rating -----")
print("Mean   :", data["User Rating"].mean())
print("Median :", data["User Rating"].median())
print("Mode   :", data["User Rating"].mode()[0])

# ==========================
# 5. Price Statistics
# ==========================

print("\n----- Price -----")
print("Mean   :", data["Price"].mean())
print("Median :", data["Price"].median())
print("Mode   :", data["Price"].mode()[0])

# ==========================
# 6. Reviews Statistics
# ==========================

print("\n----- Reviews -----")
print("Mean   :", data["Reviews"].mean())
print("Median :", data["Reviews"].median())
print("Mode   :", data["Reviews"].mode()[0])