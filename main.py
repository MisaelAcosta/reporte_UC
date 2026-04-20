from datetime import datetime
from date_utils import get_previous_week_range
from extractor import get_data_by_range
from processor import remove_duplicates_by_uniqueid
from excel_writer import export_to_excel
from mailer import send_email_with_attachment


if __name__ == "__main__":
    reference_date = datetime(2026, 4, 20, 7, 0, 0)

    start_date, end_date = get_previous_week_range(reference_date)

    print(f"Fecha de referencia: {reference_date}")
    print(f"Inicio rango: {start_date}")
    print(f"Fin rango: {end_date}")

    df = get_data_by_range(start_date, end_date)

    print(f"\nTotal registros extraídos: {len(df)}")

    if df.empty:
        print("\nNo se encontraron registros en ese rango.")
    else:
        df_clean, total_before, total_after, duplicates_removed = remove_duplicates_by_uniqueid(df)

        print("\nResultado de limpieza:")
        print(f"Total antes de limpiar: {total_before}")
        print(f"Total después de limpiar: {total_after}")
        print(f"Duplicados eliminados por uniqueid: {duplicates_removed}")

        excel_path = export_to_excel(df_clean, start_date, end_date)

        print(f"\nArchivo Excel generado correctamente:")
        print(excel_path)

        send_email_with_attachment(excel_path, start_date, end_date)

        print("\nCorreo enviado correctamente.")