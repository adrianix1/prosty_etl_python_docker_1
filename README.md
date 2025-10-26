# Projekt ETL: Pogoda i PostgreSQL

## Opis projektu
Prosty projekt ETL (Extract, Transform, Load) napisany w Pythonie, którego celem jest pobieranie aktualnych danych pogodowych z zewnętrznego API, przetwarzanie ich, a następnie zapisywanie do bazy danych PostgreSQL.

## Schemat działania
1.  **Extract (Ekstrakcja):** Skrypt łączy się z zewnętrznym API pogodowym (np. OpenWeatherMap) i pobiera dane w formacie JSON.
2.  **Transform (Transformacja):** Pobranie dane są przetwarzane w Pythonie. Skrypt filtruje je, wybiera tylko istotne informacje i przygotowuje do wstawienia do bazy danych.
3.  **Load (Ładowanie):** Przetworzone dane są ładowane do tabeli w bazie danych PostgreSQL.

## Wymagania
Aby uruchomić ten projekt, potrzebujesz:
*   **Python 3.13:** Zainstalowany w systemie.
*   **PostgreSQL:** Działająca instancja bazy danych.
*   **Klucz API:** Do wybranego API pogodowego.

### Biblioteki Python
