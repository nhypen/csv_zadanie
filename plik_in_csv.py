
import csv
import sys

def wczytaj_csv(nazwa_pliku):
    with open(nazwa_pliku, newline='', encoding='utf-8') as plik:
        return list(csv.reader(plik))

def zapisz_csv(nazwa_pliku, dane):
    with open(nazwa_pliku, 'w', newline='', encoding='utf-8') as plik:
        writer = csv.writer(plik)
        writer.writerows(dane)

def zastosuj_zmiany(dane, zmiany):
    for zmiana in zmiany:
        try:
            x_str, y_str, wartosc = zmiana.split(',')
            x = int(x_str)
            y = int(y_str)
            dane[y][x] = wartosc
        except (ValueError, IndexError):
            print(f"Błąd przy przetwarzaniu zmiany: {zmiana}")

def wyswietl_dane(dane):
    for wiersz in dane:
        print(','.join(wiersz))

def main():
    if len(sys.argv) <3:
        print("Użycie: python reader.py <plik_wejsciowy> <plik_wyjsciowy> <zmiana_1> <zmiana_2> ...")
        return

    plik_wejsciowy = sys.argv[1]
    plik_wyjsciowy = sys.argv[2]
    zmiany = sys.argv[3:]

    dane = wczytaj_csv(plik_wejsciowy)
    zastosuj_zmiany(dane, zmiany)
    wyswietl_dane(dane)
    zapisz_csv(plik_wyjsciowy, dane)

if __name__ == "__main__":
    main()