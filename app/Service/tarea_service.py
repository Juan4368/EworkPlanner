from datetime import date
from typing import List

from sqlalchemy.orm import Session

from app.models.tarea_model import Tarea
from app.domain.dto.tarea_dto import TareaCreate, TareaOut
from app.Service.utils import validate_business_dates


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


def _has_overlapping_tasks(db: Session, colaborador: str, start: date, end: date) -> bool:
    """
    Devuelve True si existe al menos una tarea del mismo colaborador
    cuyo rango de fechas solapa con [start, end] (inclusive).
    """
    q = (
        db.query(Tarea)
        .filter(
            Tarea.colaborador == colaborador,
            Tarea.fecha_inicio <= end,
            Tarea.fecha_fin >= start,
        )
    )
    return db.query(q.exists()).scalar()


def list_tareas_for_collaborator(db: Session, colaborador: str) -> List[Tarea]:
    return db.query(Tarea).filter(Tarea.colaborador == colaborador).order_by(Tarea.fecha_inicio).all()


def create_tarea(db: Session, tarea_in: TareaCreate) -> TareaOut:
    """
    Crea una tarea validando reglas de negocio:
    - fecha_inicio y fecha_fin deben ser días hábiles (validate_business_dates).
    - fecha_inicio <= fecha_fin.
    - no debe haber tareas existentes del mismo colaborador que solapen.
    Calcula duracion_habiles y persiste la entidad.
    Lanza ValueError en caso de violaciones de validación.
    """
    # Validaciones básicas
    if tarea_in.fecha_inicio > tarea_in.fecha_fin:
        raise ValueError("fecha_inicio no puede ser posterior a fecha_fin")

    # Validar que ambas fechas sean días hábiles
    validate_business_dates(tarea_in.fecha_inicio, tarea_in.fecha_fin)

    # Validar cruces/solapamientos
    if _has_overlapping_tasks(db, tarea_in.colaborador, tarea_in.fecha_inicio, tarea_in.fecha_fin):
        raise ValueError("Existe una tarea solapada para este colaborador en ese rango de fechas")

    # Calcular duración en días hábiles
    duracion = _calculate_business_days(tarea_in.fecha_inicio, tarea_in.fecha_fin)

    # Crear modelo y persistir
    tarea = Tarea(
        colaborador=tarea_in.colaborador,
        descripcion=tarea_in.descripcion,
        fecha_inicio=tarea_in.fecha_inicio,
        fecha_fin=tarea_in.fecha_fin,
        duracion_habiles=duracion,
    )

    try:
        db.add(tarea)
        db.commit()
        db.refresh(tarea)
    except Exception:
        db.rollback()
        raise

    return TareaOut.from_orm(tarea)