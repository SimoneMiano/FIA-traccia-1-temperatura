import csv

def leggi_csv(percorso):
    records = []
    with open(percorso, newline="", encoding="utf-8") as f:
        for riga in csv.DictReader(f):
            records.append({
                "date": riga["date"],
                "station": riga["station"],
                "temperature": float(riga["temperature"]),
            })
    return records

dati = leggi_csv("data/test_small.csv")
print(dati[:3])