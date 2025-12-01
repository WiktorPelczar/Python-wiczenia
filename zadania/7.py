def f(binary_number):
    """
    Sprawdza, czy ciąg zawiera tylko '0' i '1'.
    """
    for znak in binary_number:
        # Jeśli znajdziesz choć jeden nieprawidłowy znak, przerywamy i zwracamy False
        if znak != '0' and znak != '1':
            return False 
            
    # Jeśli pętla się zakończyła bez "return False", to jest poprawny ciąg binarny
    return True

if __name__ == "__main__":
    # Test 1: Błędny ciąg, oczekiwano False
    ciag_bledny = "1hds0101016"
    wynik_bledny = f(ciag_bledny)
    print(f"Czy ciąg '{ciag_bledny}' jest binarny? : {wynik_bledny} (Oczekiwano: False)") 
    
    # Test 2: Poprawny ciąg, oczekiwano True
    ciag_poprawny = "101100"
    wynik_poprawny = f(ciag_poprawny)
    print(f"Czy ciąg '{ciag_poprawny}' jest binarny? : {wynik_poprawny} (Oczekiwano: True)")


