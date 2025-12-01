def f(n1,n2,n3):
    if n1 != n2 and n2 != n3 and n3 != n1:
        return True
    else:
        return False

if __name__ == "__main__":
    # --- BLOK TESTOWY (Do sprawdzenia działania) ---
    
    # Oczekiwano: True (4, 8, 5 są różne)
    print(f"Wynik f(4, 8, 5): {f(4, 8, 5)}") 
    
    # Oczekiwano: False (2 i 2 są takie same)
    print(f"Wynik f(2, 9, 2): {f(2, 9, 2)}")

    # Oczekiwano: False (1, 1, 1 są takie same)
    print(f"Wynik f(1, 1, 1): {f(1, 1, 1)}")

    print(f"Wynik f(1, 4, 4): {f(1,4,4)}")