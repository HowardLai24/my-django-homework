import csv
import json
from pathlib import Path

# Change this to your actual file path
CSV_FILE = "merged_customer_database.csv"
JSON_FILE = "merged_customer_database.json"

def csv_to_json():
    data = []
    
    with open(CSV_FILE, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            # Clean up empty strings → None
            cleaned_row = {k: (v.strip() if v.strip() else None) for k, v in row.items()}
            
            # Optional: convert numeric fields properly
            if cleaned_row.get('Bill_amount'):
                try:
                    cleaned_row['Bill_amount'] = float(cleaned_row['Bill_amount'])
                except ValueError:
                    cleaned_row['Bill_amount'] = None
                    
            if cleaned_row.get('Units_purchased'):
                try:
                    cleaned_row['Units_purchased'] = int(cleaned_row['Units_purchased'])
                except ValueError:
                    cleaned_row['Units_purchased'] = None
            
            data.append(cleaned_row)
    
    # Write to JSON with nice formatting
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"Converted {len(data)} rows to {JSON_FILE}")

if __name__ == "__main__":
    csv_to_json()