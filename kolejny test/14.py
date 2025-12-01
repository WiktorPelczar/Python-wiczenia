def f(n1,n2,operator):
    wynik = 0

    if operator == '+':
        wynik += n1 + n2
    elif operator == '-':
        wynik += n1 - n2
    elif operator == '*':
        wynik += n1 * n2
    elif operator == '**':
        wynik += n1 ** n2
    elif operator == '%':
        wynik += n1 % n2
    return wynik






if __name__ == "__main__":
    print(f"Wynik tej operacji to : {f(3,2,'**')}")