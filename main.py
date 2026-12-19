import logging

from pathlib import Path
from src.extractor import extract_text, extract_fields
from src.validator import validate_fields
from src.report import generate_report
from src.logger import configure_logging


def main():
    base_folder = Path(__file__).resolve().parent

    input_folder = base_folder / "input"
    output_path = base_folder / "reports" / "relatorio.xlsx"

    configure_logging(base_folder / "logs")

    logging.info("Iniciando automação")

    pdf_files = list(input_folder.glob("*.pdf"))

    logging.info(f"{len(pdf_files)} documentos encontrados")

    documents = []
    errors = []

    for file in pdf_files:

        logging.info(f"Processando: {file.name}")

        try:
            text = extract_text(file)
            data = extract_fields(text)
            validated_data = validate_fields(data)

            documents.append({
                "arquivo": file.name,
                **validated_data
            })

            logging.info(f"{file.name} processado com sucesso")

        except Exception as error:
            errors.append({
                "arquivo": file.name,
                "erro": str(error)
            })

            logging.error(f"{file.name}: {error}")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        generate_report(documents, errors, output_path)
    except Exception:
        logging.exception("Falha ao gerar relatório")
        raise

    logging.info(f"Relatório gerado: {output_path}")
    logging.info(f"Documentos processados: {len(documents)}")
    logging.info(f"Documentos com erros: {len(errors)}")
    logging.info("Processamento finalizado")


if __name__ == "__main__":
    main()