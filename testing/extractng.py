import requests
import pdfplumber
import pandas as pd

def download_file(url):
    local_filename = url.split('/')[-1]

    with requests.get(url) as r:
        with open(local_filename,'wb') as f:
            f.write(r.content)
    return local_filename

file_url = "https://www.tabs3.com/support/sample/apreports.pdf"
file = download_file(file_url)

print(file)