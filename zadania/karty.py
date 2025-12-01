def f_mask(iban_number):
    początek = iban_number[0:5]
    koniec = iban_number[-3:]
    ukryte = "#" * 20

    full = początek + ukryte + koniec
    return full

if __name__ == "__main__":
    test = "PL12345678901234445555555555"
    wynik=f_mask(test)
    print(f"Wynik to: {wynik}")