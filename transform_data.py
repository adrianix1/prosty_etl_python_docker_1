import json
import logging
import pandas as pd


def wczytaj_dane_surowe(nazwa_pliku):
    """
    Wczytuje dane surowe z pliku JSON.
    """
    with open(nazwa_pliku, "r", encoding="utf-8") as f:
        return json.load(f)


def filtruj_stacje(dane, nazwa_stacji):
    """
    Zwraca dane tylko dla wybranej stacji.
    """
    wynik = [stacja for stacja in dane if stacja.get("stacja") == nazwa_stacji]
    if not wynik:
        logging.warning(f"Nie znaleziono danych dla stacji '{nazwa_stacji}'.")
    return wynik


def transformuj_dane(dane_stacji):
    """
    Przykładowe transformacje danych:
    - Konwersja do DataFrame (łatwiejsza analiza)
    - Konwersja typów liczbowych
    - Czyszczenie wartości brakujących
    - Dodanie kolumny z datą przetworzenia
    """
    df = pd.DataFrame(dane_stacji)

    # Konwersje typów
    for kol in ["temperatura", "cisnienie", "predkosc_wiatru"]:
        if kol in df.columns:
            df[kol] = pd.to_numeric(df[kol], errors="coerce")

    # Czyszczenie danych
    df = df.dropna(subset=["temperatura"])

    # Dodanie daty przetworzenia
    df["data_przetworzenia"] = pd.Timestamp.now()

    logging.info(f"Przetworzono {len(df)} rekordów po transformacji.")
    return df


def zapisz_dane_przetworzone(df, nazwa_pliku):
    """
    Zapisuje przetworzone dane do pliku JSON (lub CSV, jeśli wolisz).
    """
    df.to_json(nazwa_pliku, orient="records", force_ascii=False, indent=4)
    logging.info(f"Zapisano dane przetworzone do pliku {nazwa_pliku}.")
