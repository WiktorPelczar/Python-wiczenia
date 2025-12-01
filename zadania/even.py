def f(number, even):
    # Krok 1: Przygotowanie. Konwersja na string i inicjalizacja sumy.
    number_string = str(number)
    total_sum = 0
    
    # Krok 2: Iteracja po każdej cyfrze.
    for digit in number_string:
        # Konwersja z powrotem na liczbę, aby móc operować modulo.
        digit = int(digit)
        
        # Krok 3: WARUNEK LOGICZNY - DECYZJA SUMOWANIA
        
        # WARUNEK A: Sumowanie parzystych (gdy even jest True i cyfra jest parzysta)
        if even == True and digit % 2 == 0:
            total_sum += digit
            
        # WARUNEK B: Sumowanie nieparzystych (gdy even jest False i cyfra jest nieparzysta)
        elif even == False and digit % 2 == 1:
            total_sum += digit
            
    return total_sum

if __name__ == "__main__":
    # Test 1: f(3124, True) -> 2 + 4 = 6
    print(f"Wynik f(3124, True): {f(3124, True)} (Oczekiwano: 6)") 
    
    # Test 2: f(3124, False) -> 3 + 1 = 4
    print(f"Wynik f(3124, False): {f(3124, False)} (Oczekiwano: 4)")
    
    # Test 3: f(20576, True) -> 2 + 0 + 6 = 8
    print(f"Wynik f(20576, True): {f(20576, True)} (Oczekiwano: 8)")