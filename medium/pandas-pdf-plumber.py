import pdfplumber
import pandas as pd
import logging

try:
    with pdfplumber.open("pdfs/invoice2.pdf") as pdf:
        page = pdf.pages[0]
        page.to_image(resolution=150).debug_tablefinder().save("debug2.png")
        table = page.extract_table()
        print(table)


except Exception as ex:
    logging.error(f"An error occured: {ex}")
