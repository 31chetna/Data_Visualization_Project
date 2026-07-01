import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("data/books_1000.csv")

print(df.head())
df.info()

# Rating Count Plot

plt.figure(figsize=(8,5))

ax = sns.countplot(
    data=df,
    x="Rating",
    order=["One","Two","Three","Four","Five"],
    hue="Rating",
    palette="viridis",
    legend=False
)

plt.title("Distribution of Book Ratings", fontsize=15, fontweight="bold")
plt.xlabel("Ratings", fontsize=12)
plt.ylabel("Number of Books", fontsize=12)

# Show values on bars

for container in ax.containers:
    ax.bar_label(container)

plt.tight_layout()

plt.savefig("charts/rating_distribution.png")

plt.show()

# ===========================
# Price Distribution Histogram
# ===========================

plt.figure(figsize=(8,5))

sns.histplot(
    data=df,
    x="Price",
    bins=15,
    kde=True,
    color="skyblue"
)

plt.title("Distribution of Book Prices", fontsize=15, fontweight="bold")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()

plt.savefig("charts/price_distribution.png", dpi=300)

plt.show()

# =====================================
# Average Price by Rating
# =====================================

rating_order = ["One", "Two", "Three", "Four", "Five"]

avg_price = (
    df.groupby("Rating")["Price"]
    .mean()
    .reindex(rating_order)
)

plt.figure(figsize=(8,5))

ax = sns.barplot(
    x=avg_price.index,
    y=avg_price.values,
    hue=avg_price.index,
    palette="viridis",
    legend=False
)

plt.title("Average Book Price by Rating", fontsize=15, fontweight="bold")
plt.xlabel("Ratings", fontsize=12)
plt.ylabel("Average Price (£)", fontsize=12)

# Show values on bars
for container in ax.containers:
    ax.bar_label(container, fmt="£%.2f")

plt.tight_layout()

plt.savefig("charts/average_price_by_rating.png", dpi=300)

plt.show()

# =====================================
# Price Box Plot
# =====================================

plt.figure(figsize=(8,5))

sns.boxplot(
    data=df,
    x="Price",
    color="skyblue"
)

plt.title("Distribution of Book Prices (Box Plot)", fontsize=15, fontweight="bold")
plt.xlabel("Price (£)", fontsize=12)

plt.tight_layout()

plt.savefig("charts/price_boxplot.png", dpi=300)

plt.show()

# =====================================
# Book Availability Pie Chart
# =====================================

availability = df["Availability"].value_counts()

plt.figure(figsize=(6,6))

colors = ["#4CAF50"]

plt.pie(
    availability,
    labels=availability.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    explode=[0.05],
    shadow=True
)

plt.title(
    "Book Availability",
    fontsize=15,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig("charts/availability_pie_chart.png", dpi=300)

plt.show()

# =====================================
# Professional Dashboard
# =====================================

fig, axes = plt.subplots(2, 2, figsize=(15,10))

# -----------------------------
# Chart 1 - Rating Distribution
# -----------------------------
sns.countplot(
    data=df,
    x="Rating",
    order=["One","Two","Three","Four","Five"],
    palette="viridis",
    ax=axes[0,0]
)

axes[0,0].set_title("Book Ratings")

# -----------------------------
# Chart 2 - Price Histogram
# -----------------------------
sns.histplot(
    data=df,
    x="Price",
    bins=15,
    kde=True,
    color="skyblue",
    ax=axes[0,1]
)

axes[0,1].set_title("Price Distribution")

# -----------------------------
# Chart 3 - Average Price
# -----------------------------

avg_price = (
    df.groupby("Rating")["Price"]
      .mean()
      .reindex(["One","Two","Three","Four","Five"])
)

sns.barplot(
    x=avg_price.index,
    y=avg_price.values,
    palette="viridis",
    ax=axes[1,0]
)

axes[1,0].set_title("Average Price by Rating")

# -----------------------------
# Chart 4 - Box Plot
# -----------------------------
sns.boxplot(
    data=df,
    x="Price",
    color="lightblue",
    ax=axes[1,1]
)

axes[1,1].set_title("Price Box Plot")

plt.suptitle(
    "Books Dataset Dashboard",
    fontsize=20,
    fontweight="bold"
)

plt.tight_layout(rect=[0,0,1,0.95])

plt.savefig("dashboard/books_dashboard.png", dpi=300)

plt.show()