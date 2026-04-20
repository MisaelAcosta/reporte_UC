import pandas as pd


def remove_duplicates_by_uniqueid(df):
    """
    Elimina registros duplicados usando la columna uniqueid.
    Conserva la primera ocurrencia.
    """
    total_before = len(df)

    df_clean = df.drop_duplicates(subset=["uniqueid"], keep="first").copy()

    total_after = len(df_clean)
    duplicates_removed = total_before - total_after

    return df_clean, total_before, total_after, duplicates_removed


def prepare_dataframe_for_excel(df):
    """
    Ajusta formatos solo para el archivo Excel.
    No modifica la base de datos.
    """
    df_export = df.copy()

    # calldate con milisegundos .000
    if "calldate" in df_export.columns:
        df_export["calldate"] = pd.to_datetime(
            df_export["calldate"], errors="coerce"
        ).dt.strftime("%Y-%m-%d %H:%M:%S.000")
        df_export["calldate"] = df_export["calldate"].fillna("")

    # answer y end vacíos si vienen con fecha cero
    zero_date_values = {
        "0000-00-00 00:00:00",
        "0000-00-00 00:00:00.000",
        None,
    }

    for col in ["answer", "end"]:
        if col in df_export.columns:
            df_export[col] = df_export[col].astype(str)
            df_export[col] = df_export[col].replace("None", "")
            df_export[col] = df_export[col].replace("nan", "")
            df_export[col] = df_export[col].replace("0000-00-00 00:00:00", "")
            df_export[col] = df_export[col].replace("0000-00-00 00:00:00.000", "")
            df_export[col] = df_export[col].fillna("")

        # uniqueid y linkedid como números (para comportamiento tipo Excel del ejemplo)
    for col in ["uniqueid", "linkedid"]:
        if col in df_export.columns:
            df_export[col] = pd.to_numeric(df_export[col], errors="coerce")

    return df_export