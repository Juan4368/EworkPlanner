from __future__ import annotations
from datetime import date
from typing import Optional
from pydantic import BaseModel, root_validator


def _calculate_business_days(start: date, end: date) -> int:
    if not start or not end or start > end:
        return 0
    days = (end - start).days + 1  # inclusive
    full_weeks, extra = divmod(days, 7)
    business_days = full_weeks * 5
    start_weekday = start.weekday()  # 0 = Monday
    for i in range(extra):
        if (start_weekday + i) % 7 < 5:
            business_days += 1
    return business_days


class TareaUpdate(BaseModel):
    colaborador: Optional[str] = None
    descripcion: Optional[str] = None
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None
    duracion_habiles: Optional[int] = None

    @root_validator
    def compute_duration_if_dates_present(cls, values):
        start = values.get("fecha_inicio")
        end = values.get("fecha_fin")
        if start and end:
            if start > end:
                raise ValueError("fecha_inicio no puede ser posterior a fecha_fin")
            values["duracion_habiles"] = _calculate_business_days(start, end)
        return values


class TareaOut(BaseModel):
    id: int
    colaborador: str
    descripcion: Optional[str] = None
    fecha_inicio: date
    fecha_fin: date
    duracion_habiles: int

    class Config:
        orm_mode = True