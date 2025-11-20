from datetime import date, timedelta
from typing import Optional


def is_business_day(d: date) -> bool:
    """Devuelve True si d es día hábil (Lun-Vie)."""
    return d.weekday() < 5  # 0=Lun ... 6=Dom


def validate_business_dates(start: date, end: date) -> None:
    """
    Lanza ValueError si start o end no son días hábiles.
    Útil para validar entradas antes de procesar rangos.
    """
    if not is_business_day(start):
        raise ValueError(f"fecha de inicio debe ser día hábil (Lun-Vie): {start}")
    if not is_business_day(end):
        raise ValueError(f"fecha final debe ser día hábil (Lun-Vie): {end}")


def add_business_days(start: date, business_days: int, *, require_start_business: bool = True) -> date:
    """
    Calcula la fecha final hábil a partir de `start` contando `business_days`.
    - Si business_days <= 0 devuelve `start`.
    - El día de inicio se cuenta como 1 si es hábil (por ejemplo, business_days=1 -> same day si es hábil).
    - Si require_start_business=True se valida que `start` sea día hábil y se lanza ValueError si no lo es.
    """
    if business_days <= 0:
        return start

    if require_start_business and not is_business_day(start):
        raise ValueError(f"fecha de inicio debe ser día hábil (Lun-Vie): {start}")

    current = start
    counted = 0
    while counted < business_days:
        if is_business_day(current):
            counted += 1
            if counted == business_days:
                return current
        current += timedelta(days=1)
    return current  # por seguridad, aunque el bucle retorna antes


# Ejemplo de uso:
# from datetime import date
# validate_business_dates(date(2025,10,20), date(2025,10,24))  # valida ambos
# end = add_business_days(date(2025, 10, 24), 5)
# print(end)