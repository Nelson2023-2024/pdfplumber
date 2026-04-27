import pdfplumber

with pdfplumber.open("pdfs/invoice-template-pdf-1.pdf") as pdf:
    page = pdf.pages[0]

    # Step 1: Debug first
    page.to_image(resolution=150).debug_tablefinder().save("debug.png")

    # Step 2: Try extraction with tuned settings
    settings = {
        "vertical_strategy": "lines",
        "horizontal_strategy": "text",   # adjust based on debug output
        "snap_tolerance": 5,
        "join_tolerance": 5,
    }

    table = page.extract_table(settings)

    # Step 3: Use the data
    if table:
        headers = table[0]
        rows = table[1:]
        for row in rows:
            print(dict(zip(headers, row)))