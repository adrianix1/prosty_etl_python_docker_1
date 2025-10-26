import requests
import json
import logging
import os

def wczytaj_konfiguracje(config_path="config.json"):
    """
    Wczytuje konfigurację z pliku JSON.
    """
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Nie znaleziono pliku konfiguracyjnego: {config_path}")

    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)

def ustaw_logowanie(log_file, log_level="INFO"):
    """
    Konfiguruje system logowania.
    """
    level = getattr(logging, log_level.upper(), logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

def pobierz_i_zapisz_dane(config):
    """
    Pobiera dane synoptyczne z API IMGW dla wskazanej stacji i zapisuje je do pliku JSON.
    """
    api_url = config["api_url"]
    nazwa_stacji = config["nazwa_stacji"]
    nazwa_pliku = config["nazwa_pliku"]

    try:
        logging.info(f"Pobieranie danych z API: {api_url}")
        response = requests.get(api_url)
        response.raise_for_status()

        dane_synoptyczne = response.json()
        logging.info(f"Pobrano {len(dane_synoptyczne)} rekordów z API.")

        # Wyszukiwanie danych dla wybranej stacji
        dane_stacja = [
            stacja for stacja in dane_synoptyczne if stacja.get("stacja") == nazwa_stacji
        ]

        if not dane_stacja:
            logging.warning(f"Nie znaleziono danych dla stacji '{nazwa_stacji}'.")
            return

        # Zapisywanie danych do pliku JSON
        with open(nazwa_pliku, "w", encoding="utf-8") as f:
            json.dump(dane_stacja, f, ensure_ascii=False, indent=4)

        logging.info(f"Pomyślnie zapisano dane dla '{nazwa_stacji}' do pliku '{nazwa_pliku}'.")

    except requests.exceptions.RequestException as e:
        logging.error(f"Błąd podczas pobierania danych z API: {e}")
    except Exception as e:
        logging.exception(f"Wystąpił nieoczekiwany błąd: {e}")

if __name__ == "__main__":
    try:
        config = wczytaj_konfiguracje()
        ustaw_logowanie(config.get("log_file", "synoptyka.log"), config.get("log_level", "INFO"))
        pobierz_i_zapisz_dane(config)
    except Exception as e:
        print(f"Błąd krytyczny: {e}")
