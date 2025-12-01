def f(card_number):
    dwie_pierwsze = card_number [0:2]
    cztery_ostatnie = card_number [12:16]
    gwiazdki = "x" * 10

    full_number = dwie_pierwsze + gwiazdki + cztery_ostatnie
    return full_number

if __name__ == "__main__":
    coś = "1234567890123495"
    wynik =f(coś)
    print(f"Cały numer kart to {wynik}")
