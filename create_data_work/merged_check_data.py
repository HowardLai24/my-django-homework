import pandas as pd
import numpy as np

df_profile = pd.read_csv('Customer_profile.csv', index_col=False)
df_reg = pd.read_csv('Customer_registration.csv', index_col=False)
df_purchase = pd.read_csv('purchase_history.csv', index_col=False)


def clean_df(df):
    df.columns = df.columns.str.strip()
    df = df.drop(columns=[c for c in df.columns if 'Record' in c or 'Unnamed' in c])
    return df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

df_profile, df_reg, df_purchase = map(clean_df, [df_profile, df_reg, df_purchase])

#  Merge Registration & Profile by index (20 rows)
df_cust = pd.concat([
    df_reg[['Customer_id', 'Last_name', 'First_name', 'Email']].reset_index(drop=True),
    df_profile[['Telephone', 'Address']].reset_index(drop=True)
], axis=1)

#  Merge with Purchases (23 rows)
df_final = pd.merge(df_cust, df_purchase, on='Customer_id', how='right')

# Rule Logic
# Payment_effected default to 'N'
df_final['Payment_effected'] = df_final['Payment_effected'].fillna('N').replace(['', ' '], 'N')

# Incomplete_entry Logic
# Checks: Customer_id, Last_name, First_name, Bill_no, Product_id, Bill_amount
def check_incomplete(row):
    critical_fields = [
        row['Customer_id'], 
        row['Last_name'], 
        row['First_name'], 
        row['Bill_no'], 
        row['Product_id'], 
        row['Bill_amount']
    ]
    
    for field in critical_fields:
        # Check if the field is NaN, None, or an empty string
        if pd.isna(field) or str(field).strip() == "":
            return 'Y'
    return 'N'

df_final['Incomplete_entity'] = df_final.apply(check_incomplete, axis=1)

# Formatting & CSV Export
df_final.rename(columns={'Bill_no': 'Bill_id'}, inplace=True)
cols = ['Customer_id', 'Last_name', 'First_name', 'Email', 'Bill_id', 'Bill_amount', 
        'Payment_effected', 'Incomplete_entity', 'Product_id', 'Product_name', 
        'Units_purchased', 'Telephone', 'Address']

df_final[cols].to_csv('merged_check_database.csv', index=False)
print("Success! Processed 23 rows. Check 'merged_check_database.csv'.")
