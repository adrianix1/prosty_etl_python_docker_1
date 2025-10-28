import logging
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

def polacz_z_baza(connection_string):
    """
    Tworzy połączenie z bazą PostgreSQL.
    Przykład connection_string:
      postgresql+psycopg2://uzytkownik:haslo@localhost:5432/nazwa_bazy
    """
    try:
        engine = create_engine(connection_string)
        conn = engine.connect()
        logging.info("Połączono z bazą danych PostgreSQL.")
        return engine, conn
    except SQLAlchemyError as e:
        logging.exception(f"Błąd połączenia z bazą: {e}")
        return None, None


def zaladuj_do_bazy(df, tabela, engine, if_exists="append"):
    """
    Ładuje przetworzone dane do tabeli PostgreSQL.
    Parametry:
      - df: DataFrame z danymi
      - tabela: nazwa tabeli w bazie danych
      - engine: obiekt SQLAlchemy engine
      - if_exists: 'fail', 'replace', 'append'
    """
    try:
        df.to_sql(tabela, engine, if_exists=if_exists, index=False)
        logging.info(f"Pomyślnie załadowano dane do tabeli '{tabela}'.")
    except SQLAlchemyError as e:
        logging.exception(f"Błąd podczas ładowania danych do bazy: {e}")
