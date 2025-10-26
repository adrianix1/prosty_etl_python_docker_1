import requests
import json
import logging

# --- Konfiguracja logowania ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("synoptyka.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

def pobierz_i_zapisz_dane_synoptyczne_warszawa():
    """
    Pobiera dane synoptyczne z API IMGW dla Warszawy i zapisuje je do pliku JSON.
    """
    api_url = "https://danepubliczne.imgw.pl/api/data/synop"
    nazwa_stacji = "Warszawa"
    nazwa_pliku = "dane_synoptyczne_warszawa.json"

    try:
        # 1. Pobieranie danych z API
        logging.info(f"Pobieranie danych z API: {api_url}")
        response = requests.get(api_url)
        response.raise_for_status()  # Sprawdzanie, czy zapytanie było udane

        dane_synoptyczne = response.json()
        logging.info(f"Pobrano {len(dane_synoptyczne)} rekordów z API.")

        # 2. Wyszukiwanie danych dla Warszawy
        dane_warszawa = [
            stacja for stacja in dane_synoptyczne if stacja.get("stacja") == nazwa_stacji
        ]

        if not dane_warszawa:
            logging.warning(f"Nie znaleziono danych dla stacji '{nazwa_stacji}'.")
            return

        # 3. Zapisywanie danych do pliku JSON
        with open(nazwa_pliku, "w", encoding="utf-8") as f:
            json.dump(dane_warszawa, f, ensure_ascii=False, indent=4)

        logging.info(f"Pomyślnie zapisano dane dla Warszawy do pliku '{nazwa_pliku}'.")

    except requests.exceptions.RequestException as e:
        logging.error(f"Błąd podczas pobierania danych z API: {e}")
    except Exception as e:
        logging.exception(f"Wystąpił nieoczekiwany błąd: {e}")

if __name__ == "__main__":
    pobierz_i_zapisz_dane_synoptyczne_warszawa()
