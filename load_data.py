import logging
from sqlalchemy import create_engine, text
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
    liczba_rekordow_df = len(df)
    if liczba_rekordow_df > 0:
        try:
            with engine.connect() as conn:
                rekordy_przed = conn.execute(text(f"SELECT COUNT(*) FROM {tabela};"))
                df.to_sql(tabela, engine, if_exists=if_exists, index=False)
                
                rekordy_po = conn.execute(text(f"SELECT COUNT(*) FROM {tabela};")).scalar()
                dodane = rekordy_po - rekordy_przed.scalar()
                
                if dodane != liczba_rekordow_df:
                    logging.warning("⚠️ Liczba dodanych rekordów nie zgadza się z licznością DataFrame!")
                else:
                    logging.info(f"Pomyślnie załadowano dane do tabeli '{tabela}'.")
                    logging.info(f"Aktualna liczba rekordów w '{tabela}': {rekordy_po}, po dodaniu: {dodane}")
        except SQLAlchemyError as e:
            logging.exception(f"Błąd podczas ładowania danych do bazy: {e}")
