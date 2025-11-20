from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Configuración de la base de datos
DATABASE_URL = "sqlite:///./database.db"  # Cambia esto por tu URL de conexión a la base de datos

# Crear el motor de la base de datos
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})

# Crear una sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para modelos
Base = declarative_base()

# Dependencia para obtener la sesión de la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Importar modelos para registrar las tablas en Base.metadata
# (import aquí para evitar importaciones circular en otras partes)
try:
    from app.models import tarea_model  # noqa: F401
except Exception:
    # Si por alguna razón aún no están disponibles los modelos, evitar que falle la importación
    tarea_model = None  # type: ignore

def init_db():
    """Crear las tablas registradas por los modelos."""
    Base.metadata.create_all(bind=engine)

# Crear tablas automáticamente al cargar este módulo (opcional)
init_db()