import csv
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "homework_webpage.settings")  
django.setup()

from customers_files.models import CustomerRecord   # ← matches app name

def import_csv():
    file_path = "merged_customer_database.csv"   # put CSV here too

    if not os.path.exists(file_path):
        print(f"CSV file not found: {file_path}")
        return

    with open(file_path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        created = 0
        for row in reader:
            try:
                CustomerRecord.objects.update_or_create(
                    customer_id=row['Customer_id'].strip(),
                    defaults={
                        'last_name': row['Last_name'].strip() or None,
                        'first_name': row['First_name'].strip() or None,
                        'email': row['Email'].strip() or None,
                        'bill_id': row['Bill_id'].strip() or None,
                        'bill_amount': float(row['Bill_amount']) if row['Bill_amount'].strip() else None,
                        'payment_effected': row['Payment_effected'].strip() or 'N',
                        'incomplete_entity': row['Incomplete_entity'].strip() or 'N',
                        'product_id': row['Product_id'].strip() or None,
                        'product_name': row['Product_name'].strip() or None,
                        'units_purchased': int(row['Units_purchased']) if row['Units_purchased'].strip() else None,
                        'telephone': row['Telephone'].strip() or None,
                        'address': row['Address'].strip() or None,
                    }
                )
                created += 1
            except Exception as e:
                print(f"Error on line {reader.line_num}: {row.get('Customer_id', 'unknown')} → {e}")
                continue

    print(f"Done. Imported/updated {created} records.")

if __name__ == "__main__":
    import_csv()