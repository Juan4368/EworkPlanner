from datetime import date
from sqlalchemy import Column, Integer, String, Date, Text, event
from app.Infracture.data.database import Base


class Tarea(Base):
    __tablename__ = "tareas"

    id = Column(Integer, primary_key=True, index=True)
    colaborador = Column(String(128), nullable=False)
    descripcion = Column(Text, nullable=True)
    fecha_inicio = Column(Date, nullable=False)
    fecha_fin = Column(Date, nullable=False)
    duracion_habiles = Column(Integer, nullable=False, default=0)

    def __repr__(self):
        return (
            f"<Tarea id={self.id} colaborador={self.colaborador!r} "
            f"fecha_inicio={self.fecha_inicio} fecha_fin={self.fecha_fin} "
            f"duracion_habiles={self.duracion_habiles}>"
        )


