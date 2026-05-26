from PyPDF2 import PdfReader


def validate_pdf(file_path):

    reader = PdfReader(file_path)

    pages = len(reader.pages)

    text = reader.pages[0].extract_text()

    print(pages)

    print(text)