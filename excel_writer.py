import os
import pandas as pd
from processor import prepare_dataframe_for_excel


COLUMNS_ORDER = [
    "recid",
    "calldate",
    "clid",
    "src_o",
    "src",
    "dst",
    "dcontext",
    "channel",
    "dstchannel",
    "lastapp",
    "lastdata",
    "duration",
    "billsec",
    "disposition",
    "amaflags",
    "accountcode",
    "uniqueid",
    "userfield",
    "id",
    "blocked",
    "linkedid",
    "sequence",
    "peeraccount",
    "answer",
    "end",
]


def build_excel_filename(start_date, end_date):
    start_str = start_date.strftime("%d-%m-%Y")
    end_str = end_date.strftime("%d-%m-%Y")
    return f"Call Center 4000 - {start_str} al {end_str}.xlsx"


def export_to_excel(df, start_date, end_date, output_folder="output"):
    os.makedirs(output_folder, exist_ok=True)

    df_export = df[COLUMNS_ORDER].copy()
    df_export = prepare_dataframe_for_excel(df_export)

    filename = build_excel_filename(start_date, end_date)
    filepath = os.path.join(output_folder, filename)

    with pd.ExcelWriter(filepath, engine="openpyxl") as writer:
        df_export.to_excel(writer, index=False, sheet_name="Reporte")

        worksheet = writer.sheets["Reporte"]

        # Forzar texto en uniqueid y linkedid para no perder precisión en Excel
        header_map = {}
        for cell in worksheet[1]:
            header_map[cell.value] = cell.column_letter

        for column_name in ["uniqueid", "linkedid"]:
            column_letter = header_map.get(column_name)
            if column_letter:
                for cell in worksheet[column_letter][1:]:
                    cell.number_format = "#,##0"

        # Ajustar ancho de columnas
        for column_cells in worksheet.columns:
            max_length = 0
            column_letter = column_cells[0].column_letter

            for cell in column_cells:
                try:
                    cell_value = str(cell.value) if cell.value is not None else ""
                    if len(cell_value) > max_length:
                        max_length = len(cell_value)
                except Exception:
                    pass

            worksheet.column_dimensions[column_letter].width = max_length + 2

    return filepath