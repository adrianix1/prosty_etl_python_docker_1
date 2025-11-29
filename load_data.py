import logging
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError, OperationalError
import time


def polacz_z_baza(connection_string, max_retries=10, delay=5):
    """
    Tworzy połączenie z bazą PostgreSQL.
    Przykład connection_string:
      postgresql+psycopg2://uzytkownik:haslo@localhost:5432/nazwa_bazy
    """
    for attempt in range(1, max_retries + 1):
        try:
            logging.info(f"Próba połączenia z bazą ({attempt}/{max_retries})...")
            engine = create_engine(connection_string)
            conn = engine.connect()
            logging.info("✅ Połączono z bazą danych PostgreSQL.")
            return engine, conn
        except (OperationalError, SQLAlchemyError) as e:
            logging.warning(f"Błąd połączenia: {e}")
            if attempt < max_retries:
                logging.info(f"⏳ Ponowna próba za {delay} sek...")
                time.sleep(delay)
            else:
                logging.error("❌ Nie udało się połączyć z bazą po wielu próbach.")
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
