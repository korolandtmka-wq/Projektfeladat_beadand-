from pathlib import Path
import shutil
import os
import sys
import subprocess

class KRFileManager:
    def list_dir(self, path: Path):
        elemek = []
        for elem in sorted(path.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower())):
            meret = elem.stat().st_size if elem.is_file() else 0
            tipus = "Mappa" if elem.is_dir() else (elem.suffix.lower() if elem.suffix else "Fájl")
            elemek.append(
                {
                    "path": elem,
                    "name": elem.name,
                    "is_dir": elem.is_dir(),
                    "size": meret,
                    "type": tipus,
                }
            )
        return elemek

    def copy_item(self, src: Path, cel_mappa: Path):
        cel_mappa.mkdir(parents=True, exist_ok=True)
        cel = cel_mappa / src.name
        if src.is_dir():
            if cel.exists():
                shutil.rmtree(cel)
            shutil.copytree(src, cel)
        else:
            shutil.copy2(src, cel)

    def move_item(self, src: Path, cel_mappa: Path):
        cel_mappa.mkdir(parents=True, exist_ok=True)
        cel = cel_mappa / src.name
        shutil.move(str(src), str(cel))

    def delete_item(self, path: Path):
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()

    def open_item(self, path: Path):
        if sys.platform.startswith("win"):
            os.startfile(str(path))
        elif sys.platform == "darwin":
            subprocess.call(["open", str(path)])
        else:
            subprocess.call(["xdg-open", str(path)])

def kr_format_size(meret):
    ertek = float(meret)
    egysegek = ["B", "KB", "MB", "GB", "TB"]
    for e in egysegek:
        if ertek < 1024 or e == "TB":
            return f"{ertek:.0f} {e}"
        ertek /= 1024
