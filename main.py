import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
from pathlib import Path
from krfs import KRFileManager, kr_format_size

app = "KR Fájlkezelő"

root = tk.Tk()
root.title(app)
root.geometry("900x520")

manager = KRFileManager()
current_dir = tk.StringVar()

top = ttk.Frame(root)
top.pack(fill="x", padx=8, pady=8)

path_entry = ttk.Entry(top, textvariable=current_dir)
path_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

def load_directory(path):
    try:
        p = Path(path).resolve()
        if not p.is_dir():
            return
        items = manager.list_dir(p)
        current_dir.set(str(p))
        tree.delete(*tree.get_children())
        for info in items:
            size_text = "" if info["is_dir"] else kr_format_size(info["size"])
            tree.insert("", "end", iid=str(info["path"]), values=(info["name"], size_text, info["type"]))
    except Exception as e:
        messagebox.showerror("Hiba", str(e))

def browse_dir():
    d = filedialog.askdirectory(initialdir=current_dir.get() or None)
    if d:
        load_directory(d)

def go_up():
    if not current_dir.get():
        return
    parent = Path(current_dir.get()).parent
    load_directory(parent)

def refresh_dir():
    if current_dir.get():
        load_directory(current_dir.get())

btn_browse = ttk.Button(top, text="Tallózás", command=browse_dir)
btn_browse.pack(side="right")
btn_up = ttk.Button(top, text="Fel", command=go_up)
btn_up.pack(side="right", padx=(0, 8))
btn_refresh = ttk.Button(top, text="Frissítés", command=refresh_dir)
btn_refresh.pack(side="right", padx=(0, 8))

cols = ("Név", "Méret", "Típus")
tree = ttk.Treeview(root, columns=cols, show="headings")
for c in cols:
    tree.heading(c, text=c)
tree.column("Név", width=450, anchor="w")
tree.column("Méret", width=120, anchor="e")
tree.column("Típus", width=140, anchor="w")
tree.pack(fill="both", expand=True, padx=8, pady=(0, 8))

def get_selected_path():
    sel = tree.selection()
    if not sel:
        return None
    iid = sel[0]
    return Path(iid)

def open_selected(event=None):
    path = get_selected_path()
    if path is None:
        return
    if path.is_dir():
        load_directory(path)
    else:
        manager.open_item(path)

def delete_selected():
    path = get_selected_path()
    if path is None:
        return
    if not messagebox.askyesno("Törlés", f"Törlöd ezt?\n{path.name}"):
        return
    try:
        manager.delete_item(path)
        refresh_dir()
    except Exception as e:
        messagebox.showerror("Hiba", str(e))

def copy_selected():
    path = get_selected_path()
    if path is None:
        return
    dest = filedialog.askdirectory(initialdir=current_dir.get() or None)
    if not dest:
        return
    try:
        manager.copy_item(path, Path(dest))
        refresh_dir()
    except Exception as e:
        messagebox.showerror("Hiba", str(e))

def move_selected():
    path = get_selected_path()
    if path is None:
        return
    dest = filedialog.askdirectory(initialdir=current_dir.get() or None)
    if not dest:
        return
    try:
        manager.move_item(path, Path(dest))
        refresh_dir()
    except Exception as e:
        messagebox.showerror("Hiba", str(e))

def new_folder():
    if not current_dir.get():
        return
    name = simpledialog.askstring("Új mappa", "Mappa neve:")
    if not name:
        return
    p = Path(current_dir.get()) / name
    try:
        p.mkdir(parents=True, exist_ok=False)
        refresh_dir()
    except FileExistsError:
        messagebox.showerror("Hiba", "Már létezik ilyen mappa.")
    except Exception as e:
        messagebox.showerror("Hiba", str(e))

bottom = ttk.Frame(root)
bottom.pack(fill="x", padx=8, pady=(0, 8))

btn_open = ttk.Button(bottom, text="Megnyitás / Belépés", command=open_selected)
btn_open.pack(side="left")

btn_copy = ttk.Button(bottom, text="Másolás", command=copy_selected)
btn_copy.pack(side="left", padx=(8, 0))

btn_move = ttk.Button(bottom, text="Áthelyezés", command=move_selected)
btn_move.pack(side="left", padx=(8, 0))

btn_del = ttk.Button(bottom, text="Törlés", command=delete_selected)
btn_del.pack(side="left", padx=(8, 0))

btn_new = ttk.Button(bottom, text="Új mappa", command=new_folder)
btn_new.pack(side="left", padx=(8, 0))

btn_quit = ttk.Button(bottom, text="Kilépés", command=root.destroy)
btn_quit.pack(side="right")

tree.bind("<Double-1>", open_selected)

load_directory(Path.home())
root.mainloop()
