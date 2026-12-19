from pathlib import Path
from src.extractor import extract_text


def main():
    input_folder = Path(__file__).resolve().parent / "input"

    pdf_files = list(input_folder.glob("*.pdf"))

    for file in pdf_files:
        print(f"\nDocumento: {file.name}")

        text = extract_text(file)

        print(text)


if __name__ == "__main__":
    main()