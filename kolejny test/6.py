def f(card_number):
    początek = card_number[:2]
    koniec = card_number[-4:]
    znak = 10 * '*'

    card_number = początek + znak + koniec

    return card_number

    
if __name__ == "__main__":
    print(f"Wynik to : {f('123456789000000034256')}")