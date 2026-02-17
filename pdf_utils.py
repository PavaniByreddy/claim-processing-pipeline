from PyPDF2 import PdfReader

def extract_pages(file_path: str):
    reader = PdfReader(file_path)
    pages = []
    for i, page in enumerate(reader.pages):
        pages.append({
            "page_no": i + 1,
            "text": page.extract_text() or ""
        })
    return pages
