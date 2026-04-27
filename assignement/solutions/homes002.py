import pdfplumber
import pandas as pd
import re
from datetime import datetime

# --- CONFIGURATION ---
pdf_path = '../data/homes 0021.pdf'
output_file = 'homes_0021_fixed_headers.csv'

def format_date(date_str):
    if not date_str: return ""
    try:
        date_obj = datetime.strptime(date_str.strip(), "%d-%b-%Y")
        return f"{date_obj.day}/{date_obj.month}/{date_obj.year}"
    except: return date_str

def clean_num(text):
    if not text or str(text).strip() == "": return 0.0
    clean = re.sub(r'[^0-9.]', '', str(text))
    try: return float(clean)
    except: return 0.0

def is_date(text):
    if not text: return False
    return bool(re.match(r'\d{2}-[A-Z]{3}-\d{4}', str(text)))

rows = []

with pdfplumber.open(pdf_path) as pdf:
    # 1. METADATA EXTRACTION
    full_text = pdf.pages[0].extract_text()
    acc_no = re.search(r"Account Number:\s+(\d+)", full_text).group(1) if re.search(r"Account Number:\s+(\d+)", full_text) else ""
    acc_owner = re.search(r"Account Title:\s+(.*)", full_text).group(1) if re.search(r"Account Title:\s+(.*)", full_text) else ""
    currency = re.search(r"Account Ccy:\s+(\w+)", full_text).group(1) if re.search(r"Account Ccy:\s+(\w+)", full_text) else ""
    
    # 2. METADATA (Indices 0-12)
    rows.append([0, "", "", "AccountType: BUSINESS CURRENT", "", "", ""])
    rows.append([1, "", "", "StatementDate: 12 February 2026", "", "", ""]) 
    rows.append([2, "", "", "StatementStartDate:", "", "", ""])
    rows.append([3, "", "", "StatementEndDate:", "", "", ""])
    rows.append([4, "", "", "Branch:", "", "", ""])
    rows.append([5, "", "", f"AccountNo:{acc_no}", "", "", ""])
    rows.append([6, "", "", f"Currency:{currency}", "", "", ""])
    rows.append([7, "", "", f"AccountOwner:{acc_owner}", "", "", ""])
    rows.append([8, "", "", "Opening:0", "", "", ""])
    rows.append([9, "", "", "Closing:499.68", "", "", ""])
    rows.append([10, "", "", "PostalAddress:", "", "", ""])
    rows.append([11, "", "", "AccountEmail:", "", "", ""])
    rows.append([12, "", "", "CustomerPhoneNumber:", "", "", ""])
    
    # --- 3. THE TWO-ROW HEADER (Rows 13 and 14) ---
    # This matches your highlight exactly
    rows.append(["", "TXN_DATE", "VALUE_DATE", "DESCRIPTION", "MONEY_OUT_OR_IN", "BALANCE", "TXN_TYPE"])
    rows.append([14, "TXN_DATE", "VALUE_DATE", "DESCRIPTION", "MONEY_OUT_OR_IN", "BALANCE", "TXN_TYPE"])
    
    # 4. TRANSACTIONS
    current_idx = 15
    for page in pdf.pages:
        table = page.extract_table({"vertical_strategy": "lines", "horizontal_strategy": "lines"})
        if not table: continue
            
        for row in table:
            if len(row) >= 9 and is_date(row[0]):
                ref, det, add = row[1] or "", row[2] or "", row[3] or ""
                desc = f"{ref} {det} {add}"
                desc = " ".join(desc.split()).replace('\n', ' ')
                
                cr, dr = clean_num(row[7]), clean_num(row[6])
                amt = cr if cr > 0 else dr
                t_type = 'CR' if cr > 0 else 'DR'
                
                rows.append([
                    current_idx, 
                    format_date(row[0]), 
                    format_date(row[4]), 
                    desc, 
                    amt, 
                    row[8], 
                    t_type
                ])
                current_idx += 1

# 5. EXPORT
df = pd.DataFrame(rows)
df.to_csv(output_file, index=False, header=False)

print(f"Extraction successful! Final CSV matches two-row header format.")