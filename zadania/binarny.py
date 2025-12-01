def f_valid(phone_number):
    # Krok 1: Walidacja DŁUGOŚCI (wykonana ZAWSZE na początku)
    if len(phone_number) != 9:
        return False
        
    # Krok 2: Walidacja PIERWSZEJ CYFRY
    # Sprawdzamy, czy pierwszy znak (indeks [0]) jest cyfrą '0'
    if phone_number[0] == '0':
        return False
        
    # Krok 3: Walidacja ZNAKÓW (wykonana w pętli)
    # Sprawdzamy, czy KAŻDY znak jest cyfrą 
    # Używamy metody isdigit() do sprawdzenia, czy znak jest cyfrą
    for znak in phone_number:
        if not znak.isdigit(): # Czy ZNAK NIE JEST cyfrą?
            return False # Jeśli nie jest, natychmiast zwracamy False
            
    # Krok 4: Jeśli kod dotarł do tego miejsca, wszystkie testy zostały zaliczone
    return True 

if __name__ == "__main__":
    # Test 1: Prawidłowy numer -> True
    print(f"Test '123456789': {f_valid('123456789')} (Oczekiwano: True)") 
    
    # Test 2: Błąd - zaczyna się od zera -> False
    print(f"Test '023456789': {f_valid('023456789')} (Oczekiwano: False)") 
    
    # Test 3: Błąd - zawiera literę -> False
    print(f"Test '123A56789': {f_valid('123A56789')} (Oczekiwano: False)")