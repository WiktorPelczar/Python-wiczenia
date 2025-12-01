def f(n1,n2,n3):
    wynik = 0

    max_numbers = max(n1,n2,n3)
    min_numbers = min(n1,n2,n3)
    wynik += max_numbers - min_numbers
    
    return wynik

print(f"wynik to : {f(90,30,60)}")