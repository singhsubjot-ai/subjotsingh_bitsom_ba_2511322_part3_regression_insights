import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("BUSINESS REGRESSION DATA ANALYSIS")
print("="*80)

# Load data
df = pd.read_excel('data/business_regression_data.xlsx')

print("\n1. DATASET OVERVIEW")
print("-" * 80)
print(f"Shape: {df.shape}")
print(f"\nColumns ({len(df.columns)}):")
for i, col in enumerate(df.columns, 1):
    print(f"  {i}. {col}")

print("\n2. FIRST 10 ROWS")
print("-" * 80)
print(df.head(10))

print("\n3. DATA TYPES")
print("-" * 80)
print(df.dtypes)

print("\n4. DESCRIPTIVE STATISTICS")
print("-" * 80)
print(df.describe())

print("\n5. MISSING VALUES")
print("-" * 80)
missing = df.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "No missing values")

print("\n6. NUMERICAL VS CATEGORICAL VARIABLES")
print("-" * 80)
numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()
categorical_cols = df.select_dtypes(include=['object']).columns.tolist()

print(f"\nNumerical Variables ({len(numerical_cols)}):")
for col in numerical_cols:
    print(f"  - {col}")

print(f"\nCategorical Variables ({len(categorical_cols)}):")
for col in categorical_cols:
    unique_vals = df[col].nunique()
    print(f"  - {col}: {unique_vals} unique values")
    if unique_vals < 10:
        print(f"    Values: {df[col].unique().tolist()}")

print("\n7. CORRELATION WITH MONTHLY_SALES (if exists)")
print("-" * 80)
if 'monthly_sales' in df.columns:
    # Select only numerical columns
    numerical_df = df.select_dtypes(include=[np.number])
    correlations = numerical_df.corr()['monthly_sales'].sort_values(ascending=False)
    print(correlations)
else:
    print("Column 'monthly_sales' not found")

print("\n8. DATA QUALITY CHECKS")
print("-" * 80)
print(f"Duplicate rows: {df.duplicated().sum()}")
print(f"Total records: {len(df)}")

# Check for potential issues
for col in numerical_cols:
    if col in df.columns:
        print(f"\n{col}:")
        print(f"  Min: {df[col].min():.2f}")
        print(f"  Max: {df[col].max():.2f}")
        print(f"  Mean: {df[col].mean():.2f}")
        print(f"  Negative values: {(df[col] < 0).sum()}")
        print(f"  Zero values: {(df[col] == 0).sum()}")

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)
