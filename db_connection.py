from sqlalchemy import create_engine, text
from config import CDR_HOST, CDR_PORT, CDR_NAME, CDR_USER, CDR_PASS


def get_engine():
    connection_string = (
        f"mysql+pymysql://{CDR_USER}:{CDR_PASS}@{CDR_HOST}:{CDR_PORT}/{CDR_NAME}"
    )
    engine = create_engine(connection_string, pool_pre_ping=True)
    return engine


def test_connection():
    try:
        engine = get_engine()
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1 AS test"))
            row = result.fetchone()
            print(f"Conexión exitosa: {row[0]}")
    except Exception as e:
        print(f"Error de conexión: {e}")