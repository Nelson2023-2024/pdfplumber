import pdfplumber
import pandas as pd
import re
from datetime import datetime

# --- CONFIGURATION ---
pdf_path = r'C:\Users\user\Desktop\Code\Extraction\assignement\data\homes 0021.pdf'
output_file = 'homes_0021_transactions.csv'

# ── Helper: convert "02-JAN-2026" → "2/1/2026" ───────────────────────────────
def format_date(date_str):
    if not date_str:
        return ""
    try:
        date_obj = datetime.strptime(date_str.strip(), "%d-%b-%Y")
        return f"{date_obj.day}/{date_obj.month}/{date_obj.year}"
    except:
        return date_str

# ── Helper: strip commas and convert to float ─────────────────────────────────
def clean_num(text):
    if not text or str(text).strip() == "":
        return 0.0
    clean = re.sub(r'[^0-9.]', '', str(text))
    try:
        return float(clean)
    except:
        return 0.0

# ── Helper: check if a cell looks like a date e.g. "02-JAN-2026" ─────────────
def is_date(text):
    if not text:
        return False
    return bool(re.match(r'\d{2}-[A-Z]{3}-\d{4}', str(text).strip()))

# ── Helper: search for a pattern, return group(1) or "" if not found ──────────
def extract(pattern, text, flags=0):
    match = re.search(pattern, text, flags)
    return match.group(1).strip() if match else ""

rows = []

with pdfplumber.open(pdf_path) as pdf:

    # ── 1. READ PAGE 1 TEXT ───────────────────────────────────────────────────
    page1_text = pdf.pages[0].extract_text() or ""

    # Uncomment to see exactly what pdfplumber reads off page 1:
    # print(page1_text)

    # ── 2. EXTRACT PAGE 1 METADATA ───────────────────────────────────────────
    acc_number    = extract(r"Account Number:\s+(\S+)",                     page1_text)
    acc_title     = extract(r"Account Title:\s+(.+?)(?=\n[A-Z]|\n\n)",      page1_text, re.DOTALL)
    acc_title     = " ".join(acc_title.split())
    acc_ccy       = extract(r"Account Ccy:\s+(\S+)",                        page1_text)
    branch_code   = extract(r"Account Branch Code:\s+(\S+)",                page1_text)
    branch_name   = extract(r"Account Branch Name:\s+(.+?)(?=\s{2,}|\n)",   page1_text)
    report_from   = extract(r"Report From Date:\s+(\S+)",                   page1_text)
    report_to     = extract(r"Report To Date:\s+(\S+)",                     page1_text)
    customer_id   = extract(r"Customer ID:\s+(\S+)",                        page1_text)
    customer_name = extract(r"Customer Name:\s+(.+?)(?=\n)",                page1_text)
    customer_addr = extract(r"Customer Address:\s+(.+?)(?=\n)",             page1_text)
    short_name    = extract(r"Customer Short Name:\s+(.+?)(?=\n)",          page1_text)
    opening_bal   = extract(r"KES\s*-\s*Opening Balance\s*\n([\d,\.]+)",    page1_text)

    # ── 3. READ LAST PAGE TEXT (the summary page) ─────────────────────────────
    last_page_text = pdf.pages[-1].extract_text() or ""

    # Uncomment to see exactly what pdfplumber reads off the last page:
    # print(last_page_text)

    # The last page has this exact layout:
    # "KES - Opening Balance as per 01-JAN-2026: 33,729.02"
    # "Total Debit Amt : 26,722,737.75"
    # "Total Credit Amt : 27,212,986.00"
    # "KES - Closing Balance as per 08-APR-2026 : 523,977.27"

    opening_bal_summary = extract(r"KES\s*-\s*Opening Balance as per[\s\S]+?:\s*([\d,\.]+)", last_page_text)
    total_debit          = extract(r"Total Debit Amt\s*:\s*([\d,\.]+)",     last_page_text)
    total_credit         = extract(r"Total Credit Amt\s*:\s*([\d,\.]+)",    last_page_text)
    closing_bal          = extract(r"KES\s*-\s*Closing Balance as per[\s\S]+?:\s*([\d,\.]+)", last_page_text)

    # ── 4. COLUMN HEADER ROW (col A is empty on purpose) ─────────────────────
    rows.append(["", "TXN_DATE", "VALUE_DATE", "DESCRIPTION", "MONEY_OUT_OR_IN", "BALANCE", "TXN_TYPE"])

    # ── 5. METADATA ROWS — exact field names from the PDF ────────────────────
    rows.append([0,  "", "", f"Account Number:{acc_number}",            "", "", ""])
    rows.append([1,  "", "", f"Account Title:{acc_title}",              "", "", ""])
    rows.append([2,  "", "", f"Account Ccy:{acc_ccy}",                  "", "", ""])
    rows.append([3,  "", "", f"Account Branch Code:{branch_code}",      "", "", ""])
    rows.append([4,  "", "", f"Account Branch Name:{branch_name}",      "", "", ""])
    rows.append([5,  "", "", f"Report From Date:{report_from}",         "", "", ""])
    rows.append([6,  "", "", f"Report To Date:{report_to}",             "", "", ""])
    rows.append([7,  "", "", f"Customer ID:{customer_id}",              "", "", ""])
    rows.append([8,  "", "", f"Customer Name:{customer_name}",          "", "", ""])
    rows.append([9,  "", "", f"Customer Address:{customer_addr}",       "", "", ""])
    rows.append([10, "", "", f"Customer Short Name:{short_name}",       "", "", ""])
    # From the summary on the last page:
    rows.append([11, "", "", f"KES - Opening Balance:{opening_bal_summary or opening_bal}", "", "", ""])
    rows.append([12, "", "", f"Total Debit Amt:{total_debit}",          "", "", ""])
    rows.append([13, "", "", f"Total Credit Amt:{total_credit}",        "", "", ""])
    rows.append([14, "", "", f"KES - Closing Balance:{closing_bal}",    "", "", ""])

    # ── 6. SECOND HEADER ROW ─────────────────────────────────────────────────
    rows.append([15, "TXN_DATE", "VALUE_DATE", "DESCRIPTION", "MONEY_OUT_OR_IN", "BALANCE", "TXN_TYPE"])

    # ── 7. EXTRACT TRANSACTIONS PAGE BY PAGE ─────────────────────────────────
    current_idx = 16

    for page in pdf.pages:
        table = page.extract_table({
            "vertical_strategy":   "lines",
            "horizontal_strategy": "lines"
        })
        if not table:
            continue

        for row in table:
            if not row or len(row) < 9:
                continue
            if not is_date(row[0]):
                continue

            ref = (row[1] or "").strip()
            det = (row[2] or "").strip()
            add = (row[3] or "").strip()

            desc = " | ".join(part for part in [ref, det, add] if part)
            desc = " ".join(desc.split())

            credit = clean_num(row[7])
            debit  = clean_num(row[6])

            if credit > 0:
                amount, txn_type = credit, "CR"
            else:
                amount, txn_type = debit, "DR"

            balance = clean_num(row[8])

            rows.append([
                current_idx,
                format_date(row[0]),
                format_date(row[4]),
                desc,
                amount,
                balance,
                txn_type
            ])
            current_idx += 1

# ── 8. SAVE TO CSV ────────────────────────────────────────────────────────────
df = pd.DataFrame(rows)
df.to_csv(output_file, index=False, header=False)

print(f"✅ Done! Extracted {current_idx - 16} transactions.")
print(f"   Saved to: {output_file}")
print(f"\n--- Metadata extracted from PDF ---")
print(f"Account Number      : {acc_number}")
print(f"Account Title       : {acc_title}")
print(f"Account Ccy         : {acc_ccy}")
print(f"Branch Code         : {branch_code}")
print(f"Branch Name         : {branch_name}")
print(f"Report From Date    : {report_from}")
print(f"Report To Date      : {report_to}")
print(f"Customer ID         : {customer_id}")
print(f"Customer Name       : {customer_name}")
print(f"Customer Address    : {customer_addr}")
print(f"Customer Short Name : {short_name}")
print(f"Opening Balance     : {opening_bal_summary or opening_bal}")
print(f"Total Debit Amt     : {total_debit}")
print(f"Total Credit Amt    : {total_credit}")
print(f"Closing Balance     : {closing_bal}")