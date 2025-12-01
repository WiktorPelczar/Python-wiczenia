def f(liczba):
    if liczba % 2 == 0 and liczba > 10:
        return "Tak"
    else:
        return "Nie"

if __name__ == "__main__":
    # Linia 9
    wynik = f(18)
    # Prawidłowy print - usunęliśmy tekst komentarza!
    # Linia 11
    print(f"Liczba 18 jest parzysta i większa od 10? {wynik}")
    
    # Dodajmy kolejny test
    wynik_5 = f(5)
    print(f"Liczba 5 jest parzysta i większa od 10? {wynik_5}")