from datetime import datetime, timedelta


def get_previous_week_range(reference_date=None):
    """
    Retorna el rango completo de la semana anterior:
    desde lunes 00:00:00 hasta domingo 23:59:59

    Si no se pasa reference_date, usa la fecha actual.
    """
    if reference_date is None:
        reference_date = datetime.now()

    # Lunes actual de la semana en que corre el script
    current_monday = reference_date - timedelta(days=reference_date.weekday())

    # Lunes de la semana anterior
    previous_monday = current_monday - timedelta(days=7)

    start_date = previous_monday.replace(hour=0, minute=0, second=0, microsecond=0)
    end_date = (previous_monday + timedelta(days=6)).replace(
        hour=23, minute=59, second=59, microsecond=0
    )

    return start_date, end_date