# Przykładowe narzędzia testowania wydajności serwera

## Instrukcja użytkowania

### Instalacja i urchomienie aplikacji testowej

Stwórz środowisko wirtualne:

```
 python3 -m venv .venv
```

Uruchom je:

```
source .venv/bin/activate
```

Zainstaluj pakiety, m. in. `locust` i `playwright`.

```
python3 -m pip install -r requirements.txt
```

Tą piękną stronę możesz uruchomić teraz pisząc:

```
python app.py 
```

(obserwuj konsolę- podczas wchodzenia na wyświetlony link `localhost`, powninno widać requesty `GET`).


### Test obciążeniowy

Przejrzyj  `locust_definitions.py`, aby sprawdzić definicje symulacji użytkownika strony.


Uruchamiamy to tak:

NAJPIERW nasz serwer musi zostać postawiony pod zadanym adresem. Dlatego właśnie w `locust` możemy testować serwis z dowolnym backendem. 
Nasza strona widzi tylko requesty, wysyłane przez to narzędzie.

JEŚLI serwer już nadaje pod zadanym adresem, np. `http://127.0.0.1:5000`, uruchamiamy atak:

```
locust -f locust_definitions.py --host http://127.0.0.1:5000
```

Teraz otwieramy drugi link: `http://localhost:8089`, pokaże się interfejs graficzny, w którym możemy sterować testem obciążeniowym.

Jedyne pole wymagające wytłumaczenia to `Ramp Up` - co tyle sekund, test będzie tworzył nowego użytkownika. 


(obserwuj konsolę- powninno widać odnotowane każde symulowane zapytanie).



