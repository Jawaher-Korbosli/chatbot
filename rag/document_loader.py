
import pymupdf


def extract_text_from_pdf(file_path: str) -> str:

    document = pymupdf.open(file_path)

    full_text = ""

    for page_number, page in enumerate(document):
        page_text = page.get_text()

        full_text += page_text + "\n"

    document.close()

    return full_text
