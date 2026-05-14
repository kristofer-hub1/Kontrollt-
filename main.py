import tkinter as tk
from tkinter import messagebox
import loogika

class EelarveRakendus:
    def __init__(self, root):
        self.root = root
        self.root.title("Eelarve Jälgija")
        self.andmed = []
        self.failinimi = "andmed.csv"
        
        self.loo_kasutajaliides()
        
    def loo_kasutajaliides(self):
        tk.Label(self.root, text="Summa:").grid(row=0, column=0, sticky="w")
        self.summa_entry = tk.Entry(self.root)
        self.summa_entry.grid(row=0, column=1)
        
        tk.Label(self.root, text="Kirjeldus:").grid(row=1, column=0, sticky="w")
        self.kirj_entry = tk.Entry(self.root)
        self.kirj_entry.grid(row=1, column=1)
        
        tk.Label(self.root, text="Kategooria:").grid(row=2, column=0, sticky="w")
        self.kat_var = tk.StringVar(self.root)
        self.kat_var.set(loogika.KATEGOORIAD[0])
        self.kat_menu = tk.OptionMenu(self.root, self.kat_var, *loogika.KATEGOORIAD)
        self.kat_menu.grid(row=2, column=1, sticky="ew")
        
        self.tyyp_var = tk.StringVar(value="kulu")
        tk.Radiobutton(self.root, text="Kulu", variable=self.tyyp_var, value="kulu").grid(row=3, column=0)
        tk.Radiobutton(self.root, text="Tulu", variable=self.tyyp_var, value="tulu").grid(row=3, column=1)
        
        tk.Button(self.root, text="Lisa kulu/tulu", command=self.lisa_kirje).grid(row=4, column=0, columnspan=2, pady=5)
        
        nupupaneel = tk.Frame(self.root)
        nupupaneel.grid(row=5, column=0, columnspan=2)
        tk.Button(nupupaneel, text="Kuva kõik", command=self.kuva_koik).pack(side=tk.LEFT, padx=2)
        tk.Button(nupupaneel, text="Arvuta kokkuvõte", command=self.kuva_kokkuvote).pack(side=tk.LEFT, padx=2)
        tk.Button(nupupaneel, text="Salvesta faili", command=self.salvesta).pack(side=tk.LEFT, padx=2)
        tk.Button(nupupaneel, text="Lae failist", command=self.lae).pack(side=tk.LEFT, padx=2)
        
        self.tekstiala = tk.Text(self.root, height=15, width=50)
        self.tekstiala.grid(row=6, column=0, columnspan=2, pady=10)

    def valideeri_summa(self, sisend):
        puhas_sisend = sisend
        while puhas_sisend.startswith(" ") or puhas_sisend.endswith(" "):
            puhas_sisend = puhas_sisend.strip()
            
        try:
            puhas_sisend = puhas_sisend.replace(",", ".")
            summa = float(puhas_sisend)
            if summa <= 0:
                return -1.0
            return summa
        except ValueError:
            return -1.0

    def lisa_kirje(self):
        summa_tekst = self.summa_entry.get()
        summa = self.valideeri_summa(summa_tekst)
        
        if summa < 0:
            messagebox.showerror("Viga", "Summa peab olema positiivne number!")
            return
            
        kirjeldus = self.kirj_entry.get()
        if not kirjeldus:
            messagebox.showerror("Viga", "Kirjeldus ei tohi olla tühi!")
            return
            
        kategooria = self.kat_var.get()
        tyyp = self.tyyp_var.get()
        
        loogika.lisa_kulu_tulu(self.andmed, summa, kategooria, kirjeldus, tyyp)
        self.summa_entry.delete(0, tk.END)
        self.kirj_entry.delete(0, tk.END)
        messagebox.showinfo("Edu", "Kirje lisatud edukalt!")

    def kuva_koik(self):
        self.tekstiala.delete(1.0, tk.END)
        if not self.andmed:
            self.tekstiala.insert(tk.END, "Andmed puuduvad.\n")
            return
            
        for kirje in self.andmed:
            mark = "+" if kirje['tyyp'] == 'tulu' else "-"
            self.tekstiala.insert(tk.END, f"{mark}{kirje['summa']} EUR | {kirje['kategooria']} | {kirje['kirjeldus']}\n")

    def kuva_kokkuvote(self):
        self.tekstiala.delete(1.0, tk.END)
        kogusumma = loogika.rekursiivne_summa(self.andmed)
        statistika = loogika.arvuta_kategooriad(self.andmed)
        
        self.tekstiala.insert(tk.END, f"KOGUSUMMA: {kogusumma:.2f} EUR\n")
        self.tekstiala.insert(tk.END, "-"*30 + "\n")
        for kat, summa in statistika.items():
            self.tekstiala.insert(tk.END, f"Kategooria '{kat}': {summa:.2f} EUR\n")

    def salvesta(self):
        loogika.salvesta_csv(self.failinimi, self.andmed)
        loogika.salvesta_tekstifail_raport("raport.txt", self.andmed)
        messagebox.showinfo("Edu", "Andmed salvestatud!")

    def lae(self):
        laetud_andmed = loogika.loe_csv(self.failinimi)
        if laetud_andmed:
            self.andmed = laetud_andmed
            self.kuva_koik()
            messagebox.showinfo("Edu", "Andmed laetud!")
        else:
            messagebox.showwarning("Hoiatus", "Faili ei leitud voi see on tuhi.")

if __name__ == "__main__":
    root = tk.Tk()
    app = EelarveRakendus(root)
    root.mainloop()