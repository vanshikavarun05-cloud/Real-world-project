import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('SampleSuperstore.csv', encoding='latin1')

print(df.head())
print("First 5 Rows")
print(df.head())

print("\nDataset Info")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistical Summary")
print(df.describe())

# -----------------------------
# Total Sales by Category
# -----------------------------

plt.figure(figsize=(8,5))

sns.barplot(
    x='Category',
    y='Sales',
    data=df
)

plt.title('Sales by Category')

plt.show()

# -----------------------------
# Profit by Region
# -----------------------------

plt.figure(figsize=(8,5))

sns.barplot(
    x='Region',
    y='Profit',
    data=df
)

plt.title('Profit by Region')

plt.show()

# -----------------------------
# Sales vs Profit
# -----------------------------

plt.figure(figsize=(8,6))

sns.scatterplot(
    x='Sales',
    y='Profit',
    hue='Category',
    data=df
)

plt.title('Sales vs Profit')

plt.show()

# -----------------------------
# Correlation Heatmap
# -----------------------------

plt.figure(figsize=(8,6))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap='coolwarm'
)

plt.title('Correlation Heatmap')

plt.show()