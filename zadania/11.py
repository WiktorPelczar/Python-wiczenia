def f(sentence):
    # Krok 1: Inicjalizacja sumy (bardzo ważny krok, którego brakowało wcześniej!)
    total_sum = 0 
    
    # Krok 2: Iteracja i sumowanie kodów ASCII
    for char in sentence:
        # Używamy ord() do pobrania wartości numerycznej znaku
        ascii_value = ord(char) 
        total_sum += ascii_value
        print(f"Kod to: {ascii_value}")
        
    # Krok 3: Ostateczne sprawdzenie podzielności przez 3
    if total_sum % 3 == 0:
        return True
    else:
        return False
        
    # UWAGA: Tę funkcję można zapisać w jednej linii: return total_sum % 3 == 0

if __name__ == "__main__":
    # Test 1: f("hello world") -> Oczekiwano: True
    print(f"Wynik dla 'hello world': {f('hello world')} (Oczekiwano: True)")
    
    
    # Test 2: f("student") -> Oczekiwano: False
    print(f"Wynik dla 'student': {f('student')} (Oczekiwano: False)")
     