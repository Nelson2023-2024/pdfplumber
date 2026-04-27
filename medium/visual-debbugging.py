import pdfplumber
import logging

try:
    with pdfplumber.open("pdfs/invoice-template-pdf-1.pdf") as pdf:
        pages = pdf.pages

        for page in pages:
            im = page.to_image(resolution=150)

            # Shows detected lines (red), intersections (dots), tables (blue)
            im.debug_tablefinder()
            im.save('debug.png')
except Exception as ex:
    logging.error(f"Error occurred: {ex}")
