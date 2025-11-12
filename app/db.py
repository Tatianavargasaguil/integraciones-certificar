from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

# Cargar variables desde el archivo .env (si existe)
load_dotenv()

# Si existe la variable DATABASE_URL (Docker o entorno desplegado), se usa directamente.
# Si no, se construye a partir de las variables locales.
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    DB_USER = os.getenv("DB_USER", "middleware_user")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "TuPass")
    DB_HOST = os.getenv("DB_HOST", "localhost")  # En Docker este será 'db'
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "middleware_db")

    DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Crear el motor de conexión SQLAlchemy
engine = create_engine(DATABASE_URL, echo=True)

# Crear sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para los modelos ORM
Base = declarative_base()

def get_db():
    """Dependencia para obtener sesión en FastAPI"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
