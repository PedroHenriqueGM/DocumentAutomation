import pandas as pd


def generate_report(documents, errors, duplicates, output_path):

    df_documents = pd.DataFrame(
        documents,
        columns=["arquivo", "numero", "emitente", "data", "valor", "tipo",
        "destinatario"]
    )

    df_errors = pd.DataFrame(
        errors,
        columns=["arquivo", "erro"]
    )

    df_duplicates = pd.DataFrame(
    duplicates,
    columns=["arquivo", "original"]
)

    df_documents["valor"] = df_documents["valor"].map(float)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:

        df_documents.to_excel(
            writer,
            sheet_name="Processados",
            index=False
        )

        df_errors.to_excel(
            writer,
            sheet_name="Erros",
            index=False
        )

        df_duplicates.to_excel(
            writer,
            sheet_name="Duplicados",
            index=False
)

        sheet = writer.sheets["Processados"]

        for cell in sheet["D"][1:]:
            cell.number_format = "dd/mm/yyyy"

        for cell in sheet["E"][1:]:
            cell.number_format = '"R$" #,##0.00'