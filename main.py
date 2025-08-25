import pandas as pd

# ----------------------------------------
# ✅ 1. Load Raw CSV Files
# ----------------------------------------
df_customer = pd.read_csv("raw_data/customer.csv")
df_account = pd.read_csv("raw_data/account.csv")
df_transaction = pd.read_csv("raw_data/transaction.csv")

# ----------------------------------------
# ✅ 2. Standardize Column Names
# ----------------------------------------
def clean_columns(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df

df_customer = clean_columns(df_customer)
df_account = clean_columns(df_account)
df_transaction = clean_columns(df_transaction)

# ✅ DEBUG: Print column names to confirm
print("🔍 Account Columns:", df_account.columns.tolist())
print("🔍 Customer Columns:", df_customer.columns.tolist())
print("🔍 Transaction Columns:", df_transaction.columns.tolist())

# ----------------------------------------
# ✅ 3. Clean Customer Data
# ----------------------------------------
df_customer['dob'] = pd.to_datetime(df_customer['dob'], errors='coerce')
df_customer = df_customer.drop_duplicates(subset='customer_id')
df_customer = df_customer[df_customer['email'].str.contains('@', na=False)]
df_customer = df_customer.dropna(subset=['customer_id', 'dob'])

# ----------------------------------------
# ✅ 4. Clean Account Data
# ----------------------------------------
# 🔁 Changed from 'open_date' to 'opened_at'
df_account['opened_at'] = pd.to_datetime(df_account['opened_at'], errors='coerce')
df_account = df_account.drop_duplicates(subset='account_id')
df_account = df_account.dropna(subset=['account_id', 'customer_id'])

# ----------------------------------------
# ✅ 5. Clean Transaction Data
# ----------------------------------------
# 🔁 Changed from 'amount' to 'amount_cents'
# 🔁 Changed from 'timestamp' to 'txn_time'
df_transaction['txn_time'] = pd.to_datetime(df_transaction['txn_time'], errors='coerce')
df_transaction = df_transaction.drop_duplicates(subset='txn_id')
df_transaction = df_transaction[df_transaction['amount_cents'] > 0]
df_transaction['category'] = df_transaction['category'].str.lower().str.strip()

# ----------------------------------------
# ✅ 6. Join DataFrames
# ----------------------------------------
df_joined = df_transaction.merge(df_account, on='account_id', how='left')
df_joined = df_joined.merge(df_customer, on='customer_id', how='left')

# ----------------------------------------
# ✅ 7. Enrichment
# ----------------------------------------
df_joined['transaction_month'] = df_joined['txn_time'].dt.to_period('M')
df_joined['customer_age_at_txn'] = df_joined['txn_time'].dt.year - df_joined['dob'].dt.year

# ----------------------------------------
# ✅ 8. Save Cleaned Outputs
# ----------------------------------------
df_customer.to_csv("raw_data/cleaned_customer.csv", index=False)
df_account.to_csv("raw_data/cleaned_account.csv", index=False)
df_transaction.to_csv("raw_data/cleaned_transaction.csv", index=False)
df_joined.to_csv("raw_data/enriched_data.csv", index=False)

# ----------------------------------------
# ✅ 9. Preview Sample Output
# ----------------------------------------
print("✅ Sample Enriched Data:")
print(df_joined.head())
