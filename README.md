# Purple Lua AI

Lokalny asystent programistyczny do Lua z kolorowym terminalem dla Windows CMD, PowerShell, Linux i Termux.

## Wpisuj własne opisy

Nie musisz znać specjalnych komend ani wybierać z krótkiej listy. Napisz własnymi słowami, co chcesz stworzyć:

- `Zrób mi system ekwipunku z 40 slotami`
- `Stwórz grę survival z ekwipunkiem, zapisem postępu i zdarzeniami`
- `Napisz system komend z konfiguracją i loggerem`
- `Dodaj maszynę stanów do mojego projektu`

Silnik analizuje opis, rozpoznaje dostępne komponenty, układa plan i składa kod Lua z lokalnych modułów. Dla nierozpoznanych opisów tworzy ogólny szkielet z zachowanym opisem zamiast udawać, że zaimplementował nieznane funkcje.

## Uruchomienie

Windows:
```bat
git clone https://github.com/kaielk09/Lua.git
cd Lua
py main.py
```

Termux:
```bash
pkg install python git
git clone https://github.com/kaielk09/Lua.git
cd Lua
python main.py
```

Linux:
```bash
python3 main.py
```

## Polecenia

- Zwykły opis — analiza i generowanie kodu.
- `/build <opis>` — zapisuje projekt do `purplelua_project`; istniejące pliki nie są nadpisywane.
- `/generate <opis>` — pokazuje kod.
- `/analyze plik.lua` — analiza statyczna.
- `/history` — ostatnie polecenia.
- `/clear`, `/help`, `/exit`.

Jednorazowo:
```bash
python main.py chat "Zrób grę survival z ekwipunkiem i zapisem postępu"
python main.py build "System komend z konfiguracją i loggerem"
```

## EXE Windows

```bat
build_windows.bat
```

Wynik: `dist/PurpleLuaAI.exe`. Na Termux i Linux uruchamiaj źródła przez Python.

## Ograniczenia

To nie jest LLM. Projekt nie używa zewnętrznych API, gotowych modeli ani treningu. Rozumienie poleceń opiera się na lokalnych regułach, a generowanie — na komponowalnych modułach Lua. Możesz wpisać dowolny opis, ale funkcje spoza rozpoznanych komponentów będą wymagały dalszej implementacji. Analiza statyczna nie gwarantuje pełnej poprawności programu.
