import pandas as pd
import numpy as np

# Create Customer_profile.csv
profile_data = {
    'Last_name': ['Chan'] * 20,
    'First_name': ['John'] * 20,
    'Email': ['john@gmail.com'] * 20,
    'Telephone': ['12345678'] * 20,
    'Address': ['3 King Rd, Hong Kong'] * 20
}
pd.DataFrame(profile_data).to_csv('customer_profile_dummy.csv', index=False)

# Create Purchase_history.csv
purchase_data = {
    'Bill_no': [f'B{str(i).zfill(5)}' for i in range(1, 21)],
    'Product_id': [f'P{str(i).zfill(5)}' for i in range(1, 21)],
    'Product_name': ['Tomato'] * 20,
    'Units_purchased': [3] * 20,
    'Customer_id': [f'C{str(i).zfill(5)}' for i in range(1, 21)],
    'Bill_amount': [1000] * 20,
    'Payment_effected': [np.nan] * 20  # Rule: will be filled with 'N' later
}
pd.DataFrame(purchase_data).to_csv('purchase_history_dummy.csv', index=False)

# Create Customer_registration.csv
reg_data = {
    'Last_name': ['Chan'] * 20,
    'First_name': ['John'] * 20,
    'Email': ['john@gmail.com'] * 20,
    'Date_registered': ['2023-01-01'] * 20,p
    'Customer_id': [f'C{str(i).zfill(5)}' for i in range(1, 21)]
}
pd.DataFrame(reg_data).to_csv('customer_registration_dummy.csv', index=False)
