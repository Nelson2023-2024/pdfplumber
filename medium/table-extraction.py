import pdfplumber
import logging

try:
    with pdfplumber.open("pdfs/invoice.pdf") as pdf:
        page = pdf.pages[0]

        table = page.extract_table(
            {"vertical_strategy": "text", "horizontal_strategy": "text"}
        )
        for row in table:
            print(row)

except Exception as ex:
    logging.error(f"Error occurred: {ex}")
