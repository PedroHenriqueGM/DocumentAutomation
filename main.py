from pathlib import Path
from src.extractor import extract_text
from src.extractor import extract_text, extract_fields


def main():
    input_folder = Path(__file__).resolve().parent / "input"

    pdf_files = list(input_folder.glob("*.pdf"))

    for file in pdf_files:
        print(f"\nDocumento: {file.name}")

        text = extract_text(file)
        data = extract_fields(text)

        print(data)


if __name__ == "__main__":
    main()