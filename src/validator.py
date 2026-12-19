from datetime import datetime
from decimal import Decimal


def validate_fields(data):
    for field in ["numero", "emitente", "data", "valor"]:
        if not data.get(field):
            raise ValueError(f"Campo obrigatório ausente: {field}")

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