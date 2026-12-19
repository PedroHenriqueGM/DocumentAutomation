from pathlib import Path
from src.extractor import extract_text, extract_fields
from src.validator import validate_fields
from src.report import generate_report


def main():
    base_folder = Path(__file__).resolve().parent

    input_folder = base_folder / "input"
    output_path = base_folder / "reports" / "relatorio.xlsx"

    pdf_files = list(input_folder.glob("*.pdf"))

    documents = []
    errors = []

    for file in pdf_files:
        print(f"\nDocumento: {file.name}")

        try:
            text = extract_text(file)
            data = extract_fields(text)
            validated_data = validate_fields(data)

            documents.append({
                "arquivo": file.name,
                **validated_data
            })

            print("Processado com sucesso")

        except Exception as error:
            errors.append({
                "arquivo": file.name,
                "erro": str(error)
            })

            print(f"Erro ao processar documento: {error}")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    generate_report(documents, errors, output_path)

    print(f"\nRelatório gerado: {output_path}")
    print(f"Documentos processados: {len(documents)}")
    print(f"Documentos com erros: {len(errors)}")


if __name__ == "__main__":
    main()