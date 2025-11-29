from extract_data import (
    wczytaj_konfiguracje,
    ustaw_logowanie,
    pobierz_dane_z_api,
    zapisz_dane_surowe,
)
from transform_data import (
    wczytaj_dane_surowe,
    filtruj_stacje,
    transformuj_dane,
    zapisz_dane_przetworzone,
)
from load_data import polacz_z_baza, zaladuj_do_bazy
import logging
import os
import time

host = os.getenv("POSTGRES_HOST", "postgres")
user = os.getenv("POSTGRES_USER")
password = os.getenv("POSTGRES_PASSWORD")
db = os.getenv("POSTGRES_DB")
port = os.getenv("POSTGRES_PORT", 5432)

connection_string = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"

def main():
    try:
        config = wczytaj_konfiguracje()
        ustaw_logowanie(config.get("log_file", "synoptyka.log"), config.get("log_level", "INFO"))

        # === EXTRACT ===
        dane = pobierz_dane_z_api(config["api_url"])
        if not dane:
            return

        zapisz_dane_surowe(dane, config["nazwa_pliku_surowe"])

        # === TRANSFORM ===
        dane_surowe = wczytaj_dane_surowe(config["nazwa_pliku_surowe"])
        dane_stacji = filtruj_stacje(dane_surowe, config["nazwa_stacji"])

        if not dane_stacji:
            return

        df = transformuj_dane(dane_stacji)
        zapisz_dane_przetworzone(df, config["nazwa_pliku_przetworzone"])

        # === LOAD ===
        engine, conn = polacz_z_baza(connection_string)
        #engine, conn = polacz_z_baza(config["db_connection"])
        if engine:
            zaladuj_do_bazy(df, config["db_table"], engine, if_exists="append")
            conn.close()

        logging.info("Proces ETL zakończony pomyślnie.")

    except Exception as e:
        logging.exception(f"Błąd krytyczny: {e}")


if __name__ == "__main__":
    while True:
        try:
            main()
        except Exception as e:
            print(f"Błąd w main(): {e}")
        time.sleep(3600)  # czeka godzinę
