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
        engine, conn = polacz_z_baza(f'postgresql+psycopg2://postgres:{os.getenv("HASLO_PROJEKT_1")}@localhost:5432/baza_synoptyka')
        #engine, conn = polacz_z_baza(config["db_connection"])
        if engine:
            zaladuj_do_bazy(df, config["db_table"], engine, if_exists="append")
            conn.close()

        logging.info("Proces ETL zakończony pomyślnie.")

    except Exception as e:
        logging.exception(f"Błąd krytyczny: {e}")


if __name__ == "__main__":
    main()
