# KR Fájlkezelő

Hallgató: Kovács Roland (VV6B9K)


## Leírás
Egyszerű fájlkezelő alkalmazás. A felhasználó böngészheti a könyvtárakat, beléphet mappákba, fájlokat vagy mappákat másolhat, áthelyezhet, törölhet, illetve új mappát hozhat létre. A fájlok mérete emberileg olvasható formában jelenik meg.

## Modulok
Az alkalmazás az alábbi modulokat használja: `tkinter`, `pathlib`, `shutil` és a saját `krfs` modul.


### Tanult modulok
- `tkinter`: grafikus felület, gombok, listanézet, eseménykezelés (`command`, `<Double-1>`).
- `pathlib`: útvonalak és fájlok platformfüggetlen kezelése.

### Bemutatandó modul
- `shutil` (legalább 3 függvény használata):
  - `copy2` – fájl másolása metaadatokkal.
  - `move` – fájl vagy mappa áthelyezése.
  - `rmtree` – mappa rekurzív törlése.

### Saját modul
- `krfs.py`
  - Osztály: `KRFileManager`
    - `list_dir(path)` – könyvtár tartalmának listázása.
    - `copy_item(src, dest_dir)` – elem másolása.
    - `move_item(src, dest_dir)` – elem áthelyezése.
    - `delete_item(path)` – elem törlése.
    - `open_item(path)` – elem megnyitása operációs rendszerrel.
  - Saját függvény:
    - `kr_format_size(size)` – bájtokból emberileg olvasható méret (KB, MB stb.) előállítása.

## Saját függvény és osztály
- Saját osztály: `KRFileManager` (KR monogrammal).
- Saját függvény: `kr_format_size`.

## Indítás
- Főfájl: `main.py`
- Alapablak: `root` (Tkinter `Tk` objektum)
- Programnév: `app = "KR Fájlkezelő"`

## Használat
1. Indítás:
   ```bash
   python main.py
