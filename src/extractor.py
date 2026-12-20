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
    document_type = classify_document(text)

    patterns = {
        "fatura": {
            "emitente": r"Emitente: (.+)",
            "data": r"Data de emissão: (\d{2}/\d{2}/\d{4})",
            "valor": r"Valor total: (R\$ [\d.,]+)"
        },
        "recibo": {
            "emitente": r"Nome: (.+)",
            "data": r"Data do recebimento: (\d{2}/\d{2}/\d{4})",
            "valor": r"Valor recebido: (R\$ [\d.,]+)"
        },
        "transferencia": {
            "emitente": r"Remetente: (.+)",
            "data": r"Data da transferência: (\d{2}/\d{2}/\d{4})",
            "valor": r"Valor transferido: (R\$ [\d.,]+)"
        }
    }

    data = {
        "tipo": document_type
    }

    numero = re.search(r"Número do documento: (.+)", text)

    data["numero"] = numero.group(1) if numero else None

    for field, pattern in patterns[document_type].items():
        match = re.search(pattern, text)
        data[field] = match.group(1).strip() if match else None

    destinatario = re.search(r"Destinatário: (.+)", text)

    data["destinatario"] = (
        destinatario.group(1).strip() if destinatario else None
    )

    return data

def classify_document(text):
    if not text.strip():
        raise ValueError("Documento sem texto")

    title = text.strip().splitlines()[0].strip()

    if title == "FATURA":
        return "fatura"

    if title == "RECIBO DE PAGAMENTO":
        return "recibo"

    if title == "COMPROVANTE DE TRANSFERÊNCIA":
        return "transferencia"

    raise ValueError("Tipo de documento não suportado")

