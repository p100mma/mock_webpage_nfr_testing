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

### PLAYWRIGHT  - KONFIGURACJA

Instrukcje  różnią się dla różnych OS.

### Linux / macOS

Jak wcześniej, uruchamiamy środowisko wirtualne wcześniej utworzone, jak nie ma- wróć na początek

Instalujemy `playwright`. Ostatnie commity dodały go do requirements, więc możesz wykonać:

```
python -m pip install -r requirements.txt
```

Instalacja przeglądarek do testów np. Chromium , Firefox, Webkit:

```
playwright install chromium
playwright install firefox
playwright install webkit
```

Jeśli jakakolwiek z instalacji wyświetli błędy o brakujących zależnościach:

```
playwright install-deps chromium
```

tak samo dl innych.

### Win (PowerShell)

Sprawdzić dostępność pythona w PowerShell:

```
py --version
```

Jak nie ma: 

https://learn.microsoft.com/en-us/windows/dev-environment/python?tabs=winget`

Instalujemy z winget, krok z VS code można pominąć, jak nas nie interesuje. PowerShell urchamiany ponownie.

Wewnątrz folderu z repozytorium, tworzymy środkowisko wirtualne:

```
py -m venv .moja_nazwa_srodkowiska
```

Aktywacja:

```
.\.moja_nazwa_srodkowiska\Scripts\Activate.ps1
```

Jeśli uzyskamy błąd nt. braku uprawnień wykonywania skryptów - dobrze przeczytać, o co chodzi pod linkiem podanym w komunikacie błędu:

https://learn.microsoft.com/pl-pl/powershell/module/microsoft.powershell.core/about/about_execution_policies?view=powershell-7.6

Możemy tymczaosowo zmienić obecne ustawienia wykonywania skryptów i pozwolić na nie tymczasowo za pomocą komendy:

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Po zamnkięciu PowerShell'a, ustawienia wrócą do stanu pierwotnego.

Scope `CurrentUser`  i `RemoteSigned` to permamentna zmiana dla obecnego użytkownika.

Instalacja:

```
pip install playwright
```

Przeglądarki

```
pip install chromium
pip install webkit
pip install firefox
```

Ewentualne zależności per browser

```
pip install-deps chromium
```

### trzecia opcja

Jeśli mamy roszserzenie `Python` od Microsoft do VS Code.

No i chcemy używać VS Code.

Możemy wskazać interpreter ze środkowiska wirtulnego , który nas interesuje i otworzyć terminal

## PLAYWRIGHT - generator testów

Taka sama komenda, niezależnie od środowiska:

```
playwright codegen adresStronyDoTestów
```

Powinny uruchomić się 2 okna:

- przeglądarki, z widocznym dynamicznym podświetlaniem interkacji

- playwright inspector - generuje kod odpowiadający naszym akcjom.

Klikanie, wpisywanie treści - wszystko jest rerejstrowane. Przed zakończeniem możemy skopiować kod i zapisać do pliku z testami automatycznymi.

**Samo klikanie na strionie nie generuje asercji**, czyli składni sprawdzających oczekiwany wynik operacji.

Do tego służą przyciski na górnym pasku inspektora. 
Wybieramy dany rodzaj, potem klikamy w oknie przeglądarki i zapisujemy asercję (nie `assert` jak vanilla python tylko ich własna konstrukcja `expect()`).

### Testowanie różnych przeglądarek

Sprawdź przykładowy plik `testy.py`. Można komendę uruchomić generalnie jeszcze raz i ustawić opcję `--browser=firefox`, ale kod jest na tyle czytelny, że można samemu potem dopisać warianty pod inne przeglądarki.

https://playwright.dev/python/docs/browsers

### Testowanie różnych urządzeń

Tutaj już lepiej od początku uruchomić generator testów. 
Przykładowo, webowa wersja wikipedii nie wyświetla pola searchbox bez kliknięcia na ikonę lupy, więc oryginalne testy mogą nie przejść. Przeanalizuj drugi plik testowy w tym repozytorium - w kodzie widać, że został okreśłony inny kontekst środowiska testowego.

```
python -m playwright codegen --device="iPhone 13" --browser=webkit https://pl.wikipedia.org/wiki/Brda
```

Jak sprawdzić, jakie urządzenia można przetestować:

```
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    for name in p.devices:
        print(name)
```
