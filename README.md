# Projekt ETL: Pogoda i PostgreSQL

## Opis projektu
Kompletny projekt ETL (Extract–Transform–Load) napisany w Pythonie, którego zadaniem jest cykliczne pobieranie danych pogodowych dla Warszawy z darmowego API, przetwarzanie ich i zapisywanie do bazy danych PostgreSQL.

Pipeline uruchamiany jest raz na godzinę i działa w środowisku Docker, dzięki czemu aplikacja jest w pełni przenośna i gotowa do uruchomienia na dowolnym serwerze.

## Schemat działania
1.  **Extract (Ekstrakcja):** Skrypt łączy się z zewnętrznym API pogodowym i pobiera dane w formacie JSON.
2.  **Transform (Transformacja):** Pobranie dane są przetwarzane w Pythonie. Skrypt filtruje je, wybiera tylko istotne informacje i przygotowuje do wstawienia do bazy danych.
3.  **Load (Ładowanie):** Łączy się z bazą PostgreSQL. Przetworzone dane są ładowane do tabeli w bazie. Waliduje dodane rekordy (przed/po insercie). Obsługuje błędy połączenia i ponowne próby.

Główny plik main.py koordynuje cały pipeline, wywołując poszczególne etapy po kolei.

## Uruchamianie projektu w Dockerze
Projekt zawiera:
	**Dockerfile** – definiuje środowisko uruchomieniowe ETL
	**docker-compose.yml** – uruchamia równocześnie:
		kontener ETL (Python)
		kontener PostgreSQL wraz z bazą `baza_synoptyka`
	Pipeline wykonuje się automatycznie co godzinę dzięki logice w skrypcie Python (brak CRON-a — harmonogram jest wewnątrz aplikacji).

Aby uruchomić projekt: `docker-compose up --build`

## Struktura projektu
├── main.py
├── extract_data.py
├── transform_data.py
├── load_data.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md

## Wymagania
Aby uruchomić ten projekt, potrzebujesz:
*   **Python 3.13:** Zainstalowany w systemie.
*   **PostgreSQL:** Działająca instancja bazy danych.

### Biblioteki Python
pandas==2.3.3
Requests==2.32.5
SQLAlchemy==2.0.44
psycopg2-binary

## Pliki konfiguracyjne
Projekt wykorzystuje lokalne pliki konfiguracyjne, które **nie są przechowywane w repozytorium**:
- `.env` – zmienne środowiskowe (np. hasła, connection string)
- `config.json` – parametry konfiguracyjne pipelinu

Przed uruchomieniem projektu należy utworzyć te pliki ręcznie na podstawie szablonów:
- `example.env`
- `config.example.json`

## Rezultat działania
Po uruchomieniu projektu:
	Dane pogodowe trafiają do tabeli `dane_synoptyczne` w PostgreSQL.
	Każda godzina generuje nowy wpis pogodowy.
	Logi kontenera pokazują status:
		-połączenia z API
		-wyniki transformacji
		-liczbę dodanych rekordów do bazy
		-komunikaty o błędach, jeśli wystąpią

##Wsparcie w realizacji projektu
Projekt został częściowo zrealizowany z pomocą ChatGPT — narzędzia wspierającego w pisaniu kodu, debugowaniu i tworzeniu dokumentacji.