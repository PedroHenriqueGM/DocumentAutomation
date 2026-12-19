from pathlib import Path
from src.extractor import extract_text, extract_fields
from src.validator import validate_fields


def main():
    input_folder = Path(__file__).resolve().parent / "input"

    pdf_files = list(input_folder.glob("*.pdf"))

    for file in pdf_files:
        print(f"\nDocumento: {file.name}")

        try:
            text = extract_text(file)
            data = extract_fields(text)
            validated_data = validate_fields(data)

            print("Processado com sucesso:")
            print(validated_data)

        except Exception as error:
            print(f"Erro ao processar documento: {error}")


if __name__ == "__main__":
    main()