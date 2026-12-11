
import pandas as pd
import numpy as np
df = pd.read_excel(r"C:\Users\HOME\Downloads\ecommerce_sample_dirty_dataset (1).xlsx")
print(df.head())
print(df.describe())

# Display first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Display last 5 rows
print("LAST 5 ROWS:")
print(df.tail())

# Display number of rows and columns
print("DATASET SHAPE:")
print(df.shape)

#  Display column names
print("COLUMN NAMES:")
print(df.columns)

# Display dataset information
print("DATASET INFORMATION:")
print(df.info())

# Check missing values
print("MISSING VALUES:")
print(df.isnull().sum())

#  Check duplicate records
print("DUPLICATE ROWS:")
print(df.duplicated().sum())

print("COLUMN NAMES")
print(df.columns.tolist())


print("STATISTICAL SUMMARY")
print(df.describe(include="all"))

print("MISSING VALUES ")

print(df.isnull().sum())

print("Total missing values:")
print(df.isnull().sum().sum())

print("DUPLICATE RECORDS")

print("Total duplicate rows:", df.duplicated().sum())



print("DATA TYPES")

print(df.dtypes)

print("UNIQUE VALUES")

for column in df.columns:
    print(f"\n{column}:")
    print(df[column].unique())

# Make a copy so original dataset remains unchanged

cleaned_df = df.copy()

# Remove extra spaces from column names

cleaned_df.columns = cleaned_df.columns.str.strip()

# Remove leading/trailing spaces from text columns

text_columns = cleaned_df.select_dtypes(
    include=["object", "string"]
).columns

for column in text_columns:
    cleaned_df[column] = cleaned_df[column].str.strip()

# Replace empty strings with NaN

cleaned_df.replace(r"^\s*$", np.nan, regex=True, inplace=True)

# ==========================================
# REMOVE DUPLICATE RECORDS
# ==========================================

cleaned_df.drop_duplicates(inplace=True)

print("Duplicate records removed successfully!")

# ==========================================
# CORRECT DATA TYPES
# ==========================================

# Convert date column into datetime format

cleaned_df["Order Date"] = pd.to_datetime(
    cleaned_df["Order Date"],
    errors="coerce"
)

# Convert numeric columns into numeric format

numeric_columns = [
    "Quantity",
    "Unit Price",
    "Discount (%)",
    "Total Amount",
    "Customer Age",
    "Rating"
]

for column in numeric_columns:
    cleaned_df[column] = pd.to_numeric(
        cleaned_df[column],
        errors="coerce"
    )

# ==========================================
#  HANDLE INVALID NUMERIC VALUES
# ==========================================

# Quantity cannot be zero or negative

cleaned_df.loc[
    cleaned_df["Quantity"] <= 0, "Quantity"
] = np.nan

# Unit price cannot be negative

cleaned_df.loc[
    cleaned_df["Unit Price"] < 0, "Unit Price"
] = np.nan

# Discount must be between 0 and 100

cleaned_df.loc[
    ~cleaned_df["Discount (%)"].between(0, 100),
    "Discount (%)"
] = np.nan

# Total amount cannot be negative

cleaned_df.loc[
    cleaned_df["Total Amount"] < 0, "Total Amount"
] = np.nan

# Customer age must be between 18 and 100

cleaned_df.loc[
    ~cleaned_df["Customer Age"].between(18, 100),
    "Customer Age"
] = np.nan

# Rating must be between 1 and 5

cleaned_df.loc[
    ~cleaned_df["Rating"].between(1, 5),
    "Rating"
] = np.nan

# ==========================================
# HANDLE MISSING NUMERIC VALUES
# ==========================================

for column in numeric_columns:
    median_value = cleaned_df[column].median()

    if pd.notna(median_value):
        cleaned_df[column] = cleaned_df[column].fillna(
            median_value
        )

# ==========================================
#  HANDLE MISSING CATEGORICAL VALUES
# ==========================================

categorical_columns = [
    "Product Name",
    "Category",
    "Payment Mode",
    "Delivery Status",
    "City",
    "Region",
    "Shipping Mode",
    "Sales Channel",
    "Customer Gender",
    "Return Flag"
]

for column in categorical_columns:
    cleaned_df[column] = cleaned_df[column].fillna("Unknown")

# Missing customer IDs are marked as Unknown

cleaned_df["Customer ID"] = cleaned_df["Customer ID"].fillna(
    "Unknown"
)

# Missing coupon codes mean no coupon was recorded

cleaned_df["Coupon Code"] = cleaned_df["Coupon Code"].fillna(
    "No Coupon"
)

# Remove inconsistent capitalization and spaces

standardization_columns = [
    "Product Name",
    "Category",
    "Payment Mode",
    "Delivery Status",
    "City",
    "Region",
    "Shipping Mode",
    "Sales Channel",
    "Customer Gender",
    "Return Flag"
]

for column in standardization_columns:
    cleaned_df[column] = (
        cleaned_df[column]
        .astype("string")
        .str.strip()
        .str.title()
    )

# Restore commonly used abbreviations

cleaned_df["Payment Mode"] = cleaned_df["Payment Mode"].replace({
    "Upi": "UPI"
})

cleaned_df["Sales Channel"] = cleaned_df["Sales Channel"].replace({
    "Mobile App": "Mobile App"
})

# ==========================================
# CHECK CLEANED DATASET
# ==========================================

print("\n========== CLEANED DATASET ==========")

print(cleaned_df.head())

print("\n========== CLEANED DATASET SHAPE ==========")

print(cleaned_df.shape)

print("\n========== MISSING VALUES AFTER CLEANING ==========")

print(cleaned_df.isnull().sum())

print("\n========== DUPLICATES AFTER CLEANING ==========")

print(cleaned_df.duplicated().sum())

print("\n========== FINAL DATA TYPES ==========")

print(cleaned_df.dtypes)
print("Missing values after cleaning:")

print(cleaned_df.isnull().sum())
missing_percentage = (
    cleaned_df.isnull().mean() * 100
)

print(missing_percentage)
duplicate_orders = cleaned_df[
    cleaned_df["Order ID"].duplicated(keep=False)
]

print(duplicate_orders)
print(
    cleaned_df["Order ID"].value_counts().head(10)
)
print(
    "Invalid dates:",
    cleaned_df["Order Date"].isna().sum()
)
print("Earliest order date:")
print(cleaned_df["Order Date"].min())

print("Latest order date:")
print(cleaned_df["Order Date"].max())
print("Zero quantities:")
print((cleaned_df["Quantity"] == 0).sum())

print("Zero unit prices:")
print((cleaned_df["Unit Price"] == 0).sum())

print("Zero total amounts:")
print((cleaned_df["Total Amount"] == 0).sum())

# ==========================================
# CREATE CLEANING REPORT
# ==========================================

cleaning_report = pd.DataFrame({
    "Column Name": df.columns,
    "Missing Values Before": df.isnull().sum().values,
    "Missing Values After": cleaned_df.isnull().sum().reindex(
        df.columns
    ).values
})

print("\n========== CLEANING REPORT ==========")
print(cleaning_report)

# ==========================================
#  EXPORT CLEANED DATASET
# ==========================================

output_path = (
    r"C:\Users\HOME\Downloads\ecommerce_cleaned_dataset.xlsx"
)

with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    cleaned_df.to_excel(
        writer,
        sheet_name="Cleaned Data",
        index=False
    )

    cleaning_report.to_excel(
        writer,
        sheet_name="Cleaning Report",
        index=False
    )

print("\n===================================")
print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("Cleaned file saved at:")
print(output_path)
print("===================================")























































        




































