
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ---------------------------------------
# 1. PROJECT PATHS
# ---------------------------------------

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

DATA_PATH = PROJECT_DIR / "01_Data_Sample" / "Dataco_sample..xlsx"

OUTPUT_DIR = PROJECT_DIR / "04_Visualizations"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CLEANED_PATH = (
    PROJECT_DIR / "02_Data_Cleaned_Sample" / "Dataco_Cleaned_Ishita.xlsx"
)

# ---------------------------------------
# 2. LOAD DATASET
# ---------------------------------------

print("Loading dataset...")

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

df = pd.read_excel(DATA_PATH)

print("\nDataset loaded successfully!")
print("Dataset shape:", df.shape)

# ---------------------------------------
# 3. EXPLORATORY DATA ANALYSIS
# ---------------------------------------

print("\nFirst five rows:")
print(df.head())

print("\nLast five rows:")
print(df.tail())

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
print(df.describe(include="all"))

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nColumn data types:")
print(df.dtypes)

print("\nUnique values:")
print(df.nunique())

# ---------------------------------------
# 4. DATA CLEANING
# ---------------------------------------

print("\nStarting data cleaning...")

columns_to_drop = [
    "Product Description",
    "Order Zipcode",
    "Customer Email",
    "Customer Password",
    "Product Image",
    "Customer Street"
]

# Drop only columns that actually exist
df = df.drop(
    columns=[col for col in columns_to_drop if col in df.columns]
)

# Handle missing customer last names
if "Customer Lname" in df.columns:
    df["Customer Lname"] = df["Customer Lname"].fillna("Unknown")

# Convert date columns
date_columns = [
    "order date (DateOrders)",
    "shipping date (DateOrders)"
]

for col in date_columns:
    if col in df.columns:
        df[col] = pd.to_datetime(
            df[col],
            format="mixed",
            errors="coerce"
        )

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nShape after cleaning:", df.shape)

# ---------------------------------------
# 5. SAVE CLEANED DATASET
# ---------------------------------------

df.to_excel(CLEANED_PATH, index=False)

print("\nCleaned dataset saved successfully!")
print(CLEANED_PATH)

# ---------------------------------------
# 6. DELIVERY STATUS ANALYSIS
# ---------------------------------------

sns.set_theme(style="whitegrid")

if "Delivery Status" in df.columns:

    delivery_status = df["Delivery Status"].value_counts()

    print("\nDelivery Status:")
    print(delivery_status)

    plt.figure(figsize=(8, 5))
    delivery_status.plot(kind="bar")

    plt.title("Delivery Status Distribution")
    plt.xlabel("Delivery Status")
    plt.ylabel("Number of Orders")
    plt.xticks(rotation=0)

    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / "Delivery_Status.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close()

# ---------------------------------------
# 7. LATE DELIVERY RISK ANALYSIS
# ---------------------------------------

if "Late_delivery_risk" in df.columns:

    late = df["Late_delivery_risk"].value_counts().sort_index()

    print("\nLate Delivery Risk:")
    print(late)

    plt.figure(figsize=(6, 4))
    late.plot(kind="bar")

    plt.title("Late Delivery Risk")
    plt.xlabel("Risk")
    plt.ylabel("Number of Orders")
    plt.xticks(rotation=0)

    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / "Late_Delivery_Risk.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close()

# ---------------------------------------
# 8. SHIPPING MODE ANALYSIS
# ---------------------------------------

if "Shipping Mode" in df.columns:

    shipping = df["Shipping Mode"].value_counts()

    print("\nOrders by Shipping Mode:")
    print(shipping)

    plt.figure(figsize=(8, 5))
    shipping.plot(kind="bar")

    plt.title("Orders by Shipping Mode")
    plt.xlabel("Shipping Mode")
    plt.ylabel("Number of Orders")
    plt.xticks(rotation=0)

    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / "Shipping_Mode.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close()

# ---------------------------------------
# 9. SALES DISTRIBUTION ANALYSIS
# ---------------------------------------

if "Sales" in df.columns:

    sales = pd.to_numeric(df["Sales"], errors="coerce").dropna()

    plt.figure(figsize=(8, 5))

    sns.histplot(
        sales,
        bins=30,
        kde=True
    )

    plt.title("Sales Distribution")
    plt.xlabel("Sales")
    plt.ylabel("Count")

    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / "Sales_Distribution.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close()

# ---------------------------------------
# 10. FINAL SUMMARY
# ---------------------------------------

print("\n================================")
print("DATA ANALYSIS COMPLETED!")
print("================================")

print("Final dataset shape:", df.shape)
print("Cleaned dataset:", CLEANED_PATH)
print("Visualizations folder:", OUTPUT_DIR)
