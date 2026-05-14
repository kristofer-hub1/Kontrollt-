import os

KATEGOORIAD = ("Toit", "Transport", "Meelelahutus", "Palk", "Muu")

def lisa_kulu_tulu(andmed, summa, kategooria, kirjeldus, tyyp):
    kirje = {
        "summa": summa,
        "kategooria": kategooria,
        "kirjeldus": kirjeldus,
        "tyyp": tyyp
    }
    andmed.append(kirje)
    return andmed

def arvuta_summa(andmed):
    kogusumma = 0.0
    for kirje in andmed:
        if kirje["tyyp"] == "tulu":
            kogusumma += kirje["summa"]
        else:
            kogusumma -= kirje["summa"]
    return kogusumma

def arvuta_kategooriad(andmed):
    unikaalsed_kat = set()
    for kirje in andmed:
        unikaalsed_kat.add(kirje["kategooria"])
    
    statistika = {kat: 0.0 for kat in unikaalsed_kat}
    
    for kirje in andmed:
        mark = 1 if kirje["tyyp"] == "tulu" else -1
        statistika[kirje["kategooria"]] += kirje["summa"] * mark
        
    return statistika

def rekursiivne_summa(andmed):
    if not andmed:
        return 0.0
    
    kirje = andmed[0]
    mark = 1 if kirje["tyyp"] == "tulu" else -1
    väärtus = kirje["summa"] * mark
    
    return väärtus + rekursiivne_summa(andmed[1:])

def salvesta_csv(failinimi, andmed):
    with open(failinimi, mode="w", encoding="utf-8") as f:
        for kirje in andmed:
            rida = f"{kirje['summa']};{kirje['kategooria']};{kirje['kirjeldus']};{kirje['tyyp']}\n"
            f.write(rida)

def loe_csv(failinimi):
    andmed = []
    if not os.path.exists(failinimi):
        return andmed
        
    with open(failinimi, mode="r", encoding="utf-8") as f:
        for rida in f:
            osad = rida.strip().split(";")
            if len(osad) == 4:
                summa, kategooria, kirjeldus, tyyp = osad
                lisa_kulu_tulu(andmed, float(summa), kategooria, kirjeldus, tyyp)
    return andmed

def salvesta_tekstifail_raport(failinimi, andmed):
    statistika = arvuta_kategooriad(andmed)
    kogu = rekursiivne_summa(andmed)
    
    with open(failinimi, mode="w", encoding="utf-8") as f:
        f.write("--- EELARVE KOKKUVOTE ---\n")
        f.write(f"Konto hetkeseis: {kogu:.2f} EUR\n\n")
        f.write("Kategooriate loikes:\n")
        for kat, sum_kat in statistika.items():
            f.write(f" - {kat}: {sum_kat:.2f} EUR\n")