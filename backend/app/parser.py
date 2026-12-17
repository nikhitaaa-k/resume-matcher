import sys
import pymupdf


def extract_text(pdf_path):
    """Read every page of a PDF and return all its text as one string."""
    doc = pymupdf.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


if __name__ == "__main__":
    path = sys.argv[1]
    text = extract_text(path)
    print("Characters extracted:", len(text))
    print(text[:500])