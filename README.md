# Purple Lua AI

Lokalny asystent programistyczny Lua działający bez zewnętrznych API, gotowych modeli AI i trenowania.

## Uruchamianie w terminalu

Wymagany Python 3.10+.

```bash
python main.py
```

Uruchomi to interaktywny terminal z kolorami. Możesz wpisywać pytania, prośby o kod i polecenia.

Przykłady:
- `wyjaśnij pairs`
- `napisz kod ekwipunku`
- `/generate system komend`
- `/build system ekwipunku`
- `/analyze player.lua`
- `/help`
- `/exit`

Kolory działają w nowoczesnym Windows CMD, PowerShell, Linux i Termux. Można je wyłączyć przez `python main.py --no-color`.

## Polecenia jednorazowe

```bash
python main.py chat "Wyjaśnij pairs"
python main.py explain ipairs
python main.py generate ekwipunek
python main.py analyze player.lua
python main.py fix player.lua --dry-run
python main.py build "system ekwipunku" --output ./generated
python main.py about
```

## Windows EXE

Uruchom `build_windows.bat`. Plik pojawi się w `dist/PurpleLuaAI.exe`. EXE jest przeznaczony dla Windows; na Termux i Linux uruchamiaj źródła przez Python.

## GUI

Uruchom GUI poleceniem `python -m desktop.app` na komputerze z Pythonem i Tkinterem.

## Uczciwe ograniczenia

To silnik algorytmiczny, nie LLM. Rozpoznaje jawne wzorce, korzysta z lokalnej bazy wiedzy, reguł analizy i szablonów. Nie rozumie dowolnych poleceń tak jak duży model językowy. Nieznane żądania zgłasza zamiast wymyślać odpowiedź.
