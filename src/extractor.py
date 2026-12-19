import pdfplumber


def extract_text(file_path):
    texts = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                texts.append(text)

    return "\n".join(texts)