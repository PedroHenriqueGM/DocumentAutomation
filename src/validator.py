from datetime import datetime
from decimal import Decimal


def validate_fields(data):
    for field in ["numero", "emitente", "data", "valor"]:
        if not data.get(field):
            raise ValueError(f"Campo obrigatório ausente: {field}")
        
        if data["tipo"] == "transferencia":
            if not data.get("destinatario"):
                raise ValueError("Destinatário ausente")

    try:
        date = datetime.strptime(data["data"], "%d/%m/%Y").date()
    except ValueError:
        raise ValueError("Data inválida")

    value = Decimal(
        data["valor"]
        .replace("R$", "")
        .replace(".", "")
        .replace(",", ".")
        .strip()
    )

    if value <= 0:
        raise ValueError("O valor deve ser positivo")

    return {
        **data,
        "data": date,
        "valor": value
    }