import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Import dataset
data = pd.read_csv('IMDB Dataset.csv')

# Display first 5 rows
print(data.head(5))

# Check null values
print("\nNull Values:")
print(data.isnull().sum())

# Runtime histogram
plt.figure(figsize=(8,5))
plt.hist(data['Runtime'])
plt.ylabel("Count of movies")
plt.xlabel("Runtime")
plt.title("Runtime Distribution")
plt.show()

# IMDB Rating histogram
plt.figure(figsize=(8,5))
plt.hist(data['IMDB_Rating'])
plt.ylabel("Count of movies")
plt.xlabel("IMDB Rating")
plt.title("IMDB Rating Distribution")
plt.show()

# Runtime histogram with bins
bins_time = np.arange(80, 230, 10)

plt.figure(figsize=(8,5))
plt.hist(
    data['Runtime'],
    bins=bins_time,
    edgecolor="black",
    color="green"
)
plt.ylabel("Count of movies")
plt.xlabel("Runtime")
plt.title("Runtime Distribution (Binned)")
plt.show()

# Rating histogram with bins
bins_rating = np.arange(8, 10, 0.20)

plt.figure(figsize=(8,5))
plt.hist(
    data['IMDB_Rating'],
    bins=bins_rating,
    edgecolor="black",
    color="green"
)
plt.ylabel("Count of movies")
plt.xlabel("IMDB Rating")
plt.xticks(bins_rating, rotation=45)
plt.title("IMDB Rating Distribution (Binned)")
plt.show()