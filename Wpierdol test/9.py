def f(liczba, dzielnik):
    liczba = int(liczba)
    dzielnik = int(dzielnik)

    wynik = liczba % dzielnik
    return wynik

if __name__ == "__main__":
    print(f"Wynik to : {f(190, 4)}")