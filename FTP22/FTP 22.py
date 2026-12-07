import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
  # Read the number of records
  n = int(input().strip())

  records = []
  for _ in range(n):
    label, sales_str = input().strip().split()
    records.append({"Label": label, "Sales": float(sales_str)})

  # Load into a Pandas DataFrame (preserves input order by default)
  df = pd.DataFrame(records)

  # Calculate total sales and find the first occurrence of the highest sales value
  total_sales = df["Sales"].sum()
  max_idx = df["Sales"].idxmax()  # idxmax() returns the first index on ties
  top_label = df.loc[max_idx, "Label"]
  top_sales = df.loc[max_idx, "Sales"]

  # Print formatted text output
  print(f"Total Sales: {total_sales:.2f}")
  print(f"Highest Sales: {top_label} ({top_sales:.2f})")

  # 1. Create Matplotlib line chart
  plt.figure(figsize=(8, 5))
  plt.plot(
      df["Label"],
      df["Sales"],
      marker="o",
      linestyle="-",
      color="steelblue",
      linewidth=2,
  )
  plt.title("Sales Trend by Label", fontsize=14, fontweight="bold")
  plt.xlabel("Label", fontsize=12)
  plt.ylabel("Sales", fontsize=12)
  plt.grid(True, linestyle="--", alpha=0.6)
  plt.xticks(rotation=45 if n > 8 else 0)
  plt.tight_layout()
  plt.savefig("sales_line.png", dpi=300)
  plt.close()

  # 2. Create Seaborn bar chart
  plt.figure(figsize=(8, 5))
  # Passing order=df["Label"] guarantees exact input order is preserved
  sns.barplot(
      data=df,
      x="Label",
      y="Sales",
      order=df["Label"],
      hue="Label",
      palette="viridis",
      legend=False,
  )
  plt.title("Sales Comparison by Label", fontsize=14, fontweight="bold")
  plt.xlabel("Label", fontsize=12)
  plt.ylabel("Sales", fontsize=12)
  plt.xticks(rotation=45 if n > 8 else 0)
  plt.tight_layout()
  plt.savefig("sales_bar.png", dpi=300)
  plt.close()


if __name__ == "__main__":
  main()
