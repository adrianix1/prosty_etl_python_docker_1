import requests
import json

def pobierz_i_zapisz_dane_synoptyczne_warszawa():
    """
    Pobiera dane synoptyczne z API IMGW dla Warszawy i zapisuje je do pliku JSON.
    """
    api_url = "https://danepubliczne.imgw.pl/api/data/synop"
    nazwa_stacji = "Warszawa"
    nazwa_pliku = "dane_synoptyczne_warszawa.json"

    try:
        # 1. Pobieranie danych z API
        print(f"Pobieranie danych z API: {api_url}")
        response = requests.get(api_url)
        response.raise_for_status()  # Sprawdzanie, czy zapytanie było udane

        dane_synoptyczne = response.json()

        # 2. Wyszukiwanie danych dla Warszawy
        dane_warszawa = [
            stacja for stacja in dane_synoptyczne if stacja.get("stacja") == nazwa_stacji
        ]

        if not dane_warszawa:
            print(f"Nie znaleziono danych dla stacji '{nazwa_stacji}'.")
            return

        # 3. Zapisywanie danych do pliku JSON
        with open(nazwa_pliku, "w", encoding="utf-8") as f:
            json.dump(dane_warszawa, f, ensure_ascii=False, indent=4)

        print(f"Pomyślnie zapisano dane dla Warszawy do pliku '{nazwa_pliku}'.")

    except requests.exceptions.RequestException as e:
        print(f"Błąd podczas pobierania danych z API: {e}")
    except Exception as e:
        print(f"Wystąpił błąd: {e}")

if __name__ == "__main__":
    pobierz_i_zapisz_dane_synoptyczne_warszawa()