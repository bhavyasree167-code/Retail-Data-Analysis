
# Real World Retail Sales Data Analysis

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create retail sales dataset
data = {
    "Product": ["Laptop", "Mobile", "Headphones", "Laptop",
                "Smart Watch", "Mobile", "Keyboard", "Mouse",
                "Headphones", "Smart Watch"],
    "Category": ["Electronics", "Electronics", "Accessories",
                 "Electronics", "Accessories", "Electronics",
                 "Accessories", "Accessories", "Accessories",
                 "Accessories"],
    "Sales": [45000, 18000, 1500, 42000, 2500,
              20000, 900, 500, 1800, 3000],
    "Quantity": [2, 3, 5, 1, 4, 2, 6, 8, 3, 2]
}

df = pd.DataFrame(data)

# Calculate revenue
df["Revenue"] = df["Sales"] * df["Quantity"]

# Display dataset
print("RETAIL SALES DATA")
print(df)

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Total revenue
print("\nTOTAL REVENUE:", df["Revenue"].sum())

# Best selling products
print("\nPRODUCT SALES")
print(df.groupby("Product")["Revenue"].sum())

# Category analysis
category_sales = df.groupby("Category")["Revenue"].sum()
print("\nCATEGORY SALES")
print(category_sales)

# Product visualization
plt.figure(figsize=(9, 5))
sns.barplot(data=df, x="Product", y="Revenue", errorbar=None)
plt.xticks(rotation=45)
plt.title("Retail Product Revenue")
plt.tight_layout()
plt.savefig("product_sales.png")
plt.show()

# Category visualization
plt.figure(figsize=(7, 5))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Category Revenue Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()

# Save report
with open("Retail_Report.txt", "w") as f:
    f.write("RETAIL SALES ANALYSIS REPORT\n\n")
    f.write("Total Revenue: " + str(df["Revenue"].sum()))
    f.write("\n\nCategory Sales:\n")
    f.write(category_sales.to_string())

# Save dataset
df.to_csv("retail_sales.csv", index=False)

print("\nRETAIL DATA ANALYSIS COMPLETED!")
