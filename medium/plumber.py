import pdfplumber

# Opening a PDF - this is always your starting point
with pdfplumber.open("BSCLMR157923-Attachment-report.pdf") as pdf:
    page = pdf.pages[0]
    print(page.extract_text(layout=True))

     # Get individual words with their positions
    words = page.extract_words()
    for word in words:
        print(word['text'])

    
    # print(page.extract_text(layout=True))