import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def main():
    # Read number of sales records
    n = int(input().strip())
    records = []

    for _ in range(n):
        product, category, quantity, price = input().strip().split()
        records.append({
            "Product": product,
            "Category": category,
            "Quantity": int(quantity),
            "Price": float(price)
        })

    # Load records into a Pandas DataFrame
    df = pd.DataFrame(records)

    # Calculate revenue per record
    df["Revenue"] = df["Quantity"] * df["Price"]

    # 1. Total revenue
    total_revenue = df["Revenue"].sum()
    print(f"Total Revenue: {total_revenue:.2f}")

    # 2. Group by product: highest total revenue, tie-break alphabetically
    product_rev = df.groupby("Product", as_index=False)["Revenue"].sum()
    product_rev = product_rev.sort_values(
        by=["Revenue", "Product"],
        ascending=[False, True]
    )
    top_product = product_rev.iloc[0]["Product"]
    top_product_rev = product_rev.iloc[0]["Revenue"]
    print(f"Top Product: {top_product} ({top_product_rev:.2f})")

    # 3. Category-wise revenue in alphabetical category order
    category_rev = df.groupby("Category", as_index=False)["Revenue"].sum()
    category_rev = category_rev.sort_values(by="Category", ascending=True).reset_index(drop=True)

    print("Category-wise Revenue:")
    for _, row in category_rev.iterrows():
        print(f"  {row['Category']}: {row['Revenue']:.2f}")

    # 4. Save category summary to category_report.csv with two decimal places
    report_df = category_rev.copy()
    report_df["Revenue"] = report_df["Revenue"].map(lambda x: f"{x:.2f}")
    report_df.to_csv("category_report.csv", index=False)

    # 5. Create Seaborn bar chart and save as category_sales.png
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(8, 5))
    ax = sns.barplot(data=category_rev, x="Category", y="Revenue", hue="Category", legend=False)
    ax.set_title("Category-wise Sales Revenue")
    ax.set_xlabel("Category")
    ax.set_ylabel("Revenue")

    # Annotate bars with two-decimal values
    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f", padding=3)

    plt.tight_layout()
    plt.savefig("category_sales.png", dpi=300)
    plt.close()

if __name__ == "__main__":
    main()
