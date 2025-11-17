import tkinter as tk
import tkinter.messagebox as msg
from tkinter import *
from tkinter import ttk
import sqlite3

def koneksi():
    con = sqlite3.connect("Testing.db")
    return con

def create_table():
    con = koneksi()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Biologi INTEGER,
            Fisika INTEGER,
            Inggris INTEGER,
            Prediksi_Fakultas TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()

def Insert_Siswa(Name: str, Biologi: int, Fisika: int, Inggris: int, Prediksi_Fakultas: str):
    con = koneksi()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO students (Name, Biologi, Fisika, Inggris, Prediksi_Fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (Name, Biologi, Fisika, Inggris, Prediksi_Fakultas))
    con.commit()
    rowid = cur.lastrowid
    con.close()
    return rowid

def readsiswa():
    con = koneksi()
    cur = con.cursor()
    cur.execute("SELECT * FROM students ORDER BY Id")
    rows = cur.fetchall()
    con.close()
    return rows

create_table()

class Mahasiswa(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Input Nilai Siswa")
        self.geometry("1600x900")
        self.configure(bg="#e1e8f1")

        frm = tk.Frame(self, bg="#ffffff", padx=12, pady=12)
        frm.pack(padx=16, pady=12, fill="x")

        tk.Label(frm, text="Nama:", bg="#ffffff").grid(row=0, column=0, sticky="w")
        self.ent_Name = tk.Entry(frm, width=30)
        self.ent_Name.grid(row=0, column=1, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Biologi", bg="#ffffff").grid(row=2, column=0, sticky="w")
        self.ent_Biologi = tk.Entry(frm, width=30)
        self.ent_Biologi.grid(row=2, column=1, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Fisika", bg="#ffffff").grid(row=2, column=2, sticky="w")
        self.ent_Fisika = tk.Entry(frm, width=30)
        self.ent_Fisika.grid(row=2, column=3, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Inggris", bg="#ffffff").grid(row=2, column=4, sticky="w")
        self.ent_Inggris = tk.Entry(frm, width=30)
        self.ent_Inggris.grid(row=2, column=5, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Nilai (0-100):").grid(row=1,)

        btn_frame = tk.Frame(frm, bg="#FFFFFF")
        btn_frame.grid(row=3, column=0, columnspan=2, pady=(6,0))

        self.btn_add = tk.Button(btn_frame, text="Tambah", width=10, command=self.insertdata)
        self.btn_add.grid(row= 3, column=0)
        self.btn_refresh = tk.Button(btn_frame, text="Refresh", width=10, command=self.read_data)
        self.btn_refresh.grid(row= 3, column=1, padx= 10)

        cols = ("Id", "Name", "Biologi", "Fisika", "Inggris", "Prediksi Fakultas" )
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        self.tree.heading("Id", text="ID")
        self.tree.column("Id", width=50, anchor="center")
        self.tree.heading("Name", text="Nama")
        self.tree.column("Name", width=200, anchor="center")
        self.tree.heading("Biologi", text="Biologi")
        self.tree.column("Biologi", width=200, anchor="center")
        self.tree.heading("Fisika", text="Fisika")
        self.tree.column("Fisika", width=200, anchor="center")
        self.tree.heading("Inggris", text="Inggris")
        self.tree.column("Inggris", width=200, anchor="center")
        self.tree.heading("Prediksi Fakultas", text="Prediksi Fakultas")
        self.tree.column("Prediksi Fakultas", width=200, anchor="center")
        self.tree.pack(padx=16, pady=(0,12), fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.read_data()

    def clear_inputs(self):
        self.ent_Name.delete(0, tk.END)
        self.ent_Biologi.delete(0, tk.END)
        self.ent_Fisika.delete(0, tk.END)
        self.ent_Inggris.delete(0, tk.END)
        

    def validate_inputs(self):
        name = self.ent_Name.get().strip()
        Biologi_str = self.ent_Biologi.get().strip()
        Fisika_str = self.ent_Fisika.get().strip()
        Inggris_str = self.ent_Inggris.get().strip()
        if not name or not Biologi_str or not Fisika_str or not Inggris_str:
            msg.showwarning("Peringatan", "Input tidak boleh kosong.")
            return None
        try:
            Bio = int(Biologi_str)
            Fis = int (Fisika_str)
            Ing = int(Inggris_str)
            if Bio < 0 or Fis < 0 or Ing < 0:
                raise ValueError
        except ValueError:
            msg.showerror("Salah", "Nilai harus bilangan bulat >= 0.")
            return None
        return name, Bio, Fis, Ing
    
    
    def Prediksi_Fakultas(self, Bio, Fis, Ing):
        if Bio > Fis and Bio > Ing:
            return "Kedokteran"
        elif Fis > Bio and Fis > Ing:
            return "Teknik"
        elif Ing > Bio and Ing > Fis:
            return "Bahasa"
    
    def insertdata(self):
        val = self.validate_inputs()
        if not val:
            return
        name, Bio, Fis, Ing = val
        fakultas = self.Prediksi_Fakultas( Bio, Fis, Ing)
        try:
            new_id = Insert_Siswa(name, Bio, Fis, Ing, fakultas )
            msg.showinfo("Sukses", f"Prediksi masuk fakultas: {fakultas}).")
            self.read_data()
            self.clear_inputs()
        except Exception as e:
            msg.showerror("DB Error", str(e))

    def on_tree_select(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        item = self.tree.item(sel[0])
        _, name, Bio, Fis, Ing = item["values"]
        self.ent_Name.insert(0, name)
        self.ent_Biologi.insert(0, str(Bio))
        self.ent_Fisika.insert(0, str(Fis))
        self.ent_Inggris.insert(0, str(Ing))

    def read_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            rows = readsiswa()
            for r in rows:
                self.tree.insert("", tk.END, values=r)
        except Exception as e:
            msg.showerror("DB Error", str(e))

if __name__ == "__main__":
    app = Mahasiswa()
    app.mainloop()