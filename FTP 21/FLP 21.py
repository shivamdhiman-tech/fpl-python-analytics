import pandas as pd

def main():
    # Read the number of records
    n = int(input().strip())
    
    # Read category-value records
    records = []
    for _ in range(n):
        line = input().strip().split()
        category = line[0]
        value = line[1]
        records.append({"category": category, "value": value})
        
    # Load records into a Pandas DataFrame
    df = pd.DataFrame(records)
    
    # Convert the value column into numeric data ('NA' becomes NaN)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    
    # Count the number of missing values to be filled
    missing_count = int(df["value"].isna().sum())
    
    # Replace each missing value with the mean of its category
    df["value"] = df["value"].fillna(df.groupby("category")["value"].transform("mean"))
    
    # Display the number of missing values filled
    print(f"Missing values filled: {missing_count}")
    
    # Display the final average for each category in alphabetical order (2 decimal places)
    print("Category Averages:")
    category_means = df.groupby("category")["value"].mean().sort_index()
    for category, avg in category_means.items():
        print(f"{category}: {avg:.2f}")
        
    # Save the cleaned records to cleaned_data.csv
    df.to_csv("cleaned_data.csv", index=False)

if __name__ == "__main__":
    main()
