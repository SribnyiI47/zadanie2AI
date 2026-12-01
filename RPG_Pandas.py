import pandas as pd

# Dane początkowe
dane = {
    "postac": [
        "Rycerz A", "Rycerz B", "Rycerz C",
        "Mag A", "Mag B", "Mag C",
        "Lucznik A", "Lucznik B", "Lucznik C"
    ],
    "klasa": [
        "Wojownik", "Wojownik", "Wojownik",
        "Mag", "Mag", "Mag",
        "Lucznik", "Lucznik", "Lucznik"
    ],
    "atak": [70, 75, 65, 95, 100, 90, 85, 82, 88],
    "obrona": [90, 85, 95, 35, 30, 40, 50, 55, 45],
    "wygrane": [6, 7, 5, 8, 7, 6, 7, 6, 8]
}

df = pd.DataFrame(dane)
print("Dane początkowe:")
print(df)

# Zadanie 1 - nazwy wszystkich postaci
print("\nZadanie 1 - nazwy postaci:")
print(df["postac"])

# Zadanie 2 - średni atak
print("\nZadanie 2 - średni atak:")
print(round(df["atak"].mean(), 2))

# Zadanie 3 - największa liczba wygranych walk
print("\nZadanie 3 - największa liczba wygranych:")
print(df["wygrane"].max())

# Zadanie 4 - zmiana ataku Rycerza A w danych początkowych
print("\nZadanie 4 - średni atak po zmianie:")
dane["atak"][0] = 100
df = pd.DataFrame(dane)
print(round(df["atak"].mean(), 2))

# Przywrócenie początkowych danych
dane["atak"][0] = 70
df = pd.DataFrame(dane)

# Zadanie 5 - postacie z minimum 7 wygranymi
print("\nZadanie 5 - minimum 7 wygranych:")
print(df[df["wygrane"] >= 7])

# Zadanie 6 - sortowanie według ataku malejąco
print("\nZadanie 6 - sortowanie według ataku:")
print(df.sort_values("atak", ascending=False))

# Zadanie 7 - średni atak każdej klasy
print("\nZadanie 7 - średni atak każdej klasy:")
print(df.groupby("klasa")["atak"].mean())

# Zadanie 8 - zmiana ataku Maga B i nowa średnia klasy Mag
print("\nZadanie 8 - średni atak magów po zmianie:")
df.loc[df["postac"] == "Mag B", "atak"] = 90
print(round(df[df["klasa"] == "Mag"]["atak"].mean(), 2))
