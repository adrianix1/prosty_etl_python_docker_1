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


def pobierz_dane_z_api(api_url):
    """
    Pobiera dane z API IMGW.
    """
    try:
        logging.info(f"Pobieranie danych z API: {api_url}")
        response = requests.get(api_url)
        response.raise_for_status()
        dane = response.json()
        logging.info(f"Pobrano {len(dane)} rekordów.")
        return dane
    except requests.exceptions.RequestException as e:
        logging.error(f"Błąd podczas pobierania danych: {e}")
        return []


def zapisz_dane_surowe(dane, nazwa_pliku):
    """
    Zapisuje surowe dane do pliku JSON.
    """
    try:
        with open(nazwa_pliku, "w", encoding="utf-8") as f:
            json.dump(dane, f, ensure_ascii=False, indent=4)
        logging.info(f"Zapisano dane surowe do pliku {nazwa_pliku}.")
    except Exception as e:
        logging.exception(f"Błąd podczas zapisywania danych: {e}")
