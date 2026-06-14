from pypdf import PdfReader
import re

def load_pdf(pdf_file):

    reader = PdfReader(pdf_file)

    pages = []

    for page_num, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:

            text = re.sub(r'\s+', ' ', text)

            pages.append({
                "page": page_num,
                "text": text
            })

    return pages