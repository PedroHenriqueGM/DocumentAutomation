import pdfplumber
import re

def extract_text(file_path):
    texts = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                texts.append(text)

    return "\n".join(texts)

def extract_fields(text):
    numero = re.search(r"Número do documento: (.+)", text)
    emitente = re.search(r"Emitente: (.+)", text)
    data = re.search(r"Data de emissão: (\d{2}/\d{2}/\d{4})", text)
    valor = re.search(r"Valor total: (R\$ [\d.,]+)", text)

    return {
        "numero": numero.group(1) if numero else None,
        "emitente": emitente.group(1) if emitente else None,
        "data": data.group(1) if data else None,
        "valor": valor.group(1) if valor else None
    }

