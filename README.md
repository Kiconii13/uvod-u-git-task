# Kalkulator — Git zadatak u paru

Mali konzolni kalkulator napisan u Python-u, bez dodatnih biblioteka. Služi kao zajednički
projekat za vežbu timskog rada sa Git-om.

## Kako program trenutno radi

U fajlu `main.py` već postoje tri funkcije:

| Funkcija | Šta vraća |
|---|---|
| `saberi(a, b)` | `a + b` |
| `oduzmi(a, b)` | `a - b` |
| `pomnozi(a, b)` | `a * b` |

Funkcija `main()` poziva te tri funkcije sa fiksnim vrednostima `a = 12` i `b = 5` i
ispisuje rezultate. Vrednosti su namerno fiksne — cilj vežbe je Git, a ne unos podataka.

Pokretanje:

```bash
python main.py
```

Izlaz:

```
Kalkulator
12 + 5 = 17
12 - 5 = 7
12 * 5 = 60
```

## Zadatak

Radite u paru. Oba programera kreću od **iste početne verzije grane `main`**, svako radi
na **svojoj grani**, a gotov rad šalje na GitHub i spaja u `main` preko Pull Request-a.

| Uloga | Grana | Zadatak |
|---|---|---|
| **Programer A** | `feature/deljenje` | Dodaj funkciju `podeli(a, b)` koja vraća `a / b` i prikaži rezultat deljenja u `main()` |
| **Programer B** | `feature/ostatak` | Dodaj funkciju `ostatak(a, b)` koja vraća `a % b` i prikaži rezultat u `main()` |

Pravila:

- Nijedan programer ne radi direktno na grani `main`.
- Obe grane moraju biti napravljene od iste početne verzije `main` grane i poslate na
  GitHub **pre** nego što se ijedna spoji u `main`.
- Prvo se spaja Pull Request jednog programera, a drugi programer zatim spaja ažuriranu
  `main` granu sa svojom. Tada će doći do **merge conflict-a** koji rešavate ručno.
- Na kraju, u grani `main` moraju da rade **obe** funkcije: i deljenje i ostatak.

## Kriterijumi uspeha

- `python main.py` na grani `main` ispisuje svih pet računanja:

  ```
  Kalkulator
  12 + 5 = 17
  12 - 5 = 7
  12 * 5 = 60
  12 / 5 = 2.4
  12 % 5 = 2
  ```

  Redosled poslednje dve linije nije bitan.
- U kodu nema konfliktnih oznaka (`<<<<<<<`, `=======`, `>>>>>>>`).
- Oba Pull Request-a su spojena u `main`.
