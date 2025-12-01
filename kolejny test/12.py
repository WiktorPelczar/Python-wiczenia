def f(n):
    # Obsługa n=1 i n=0 (warunki bazowe)
    if n <= 0:
        return ""
    if n == 1:
        return "*"
        
    result = ""
    
    # 1. Iteracja n-1 razy (dla wszystkich gwiazdek i ukośników)
    # Przykład dla n=4: pętla wykonuje się 3 razy (i=0, 1, 2)
    for i in range(n - 1):
        # Dodajemy parę: Gwiazdka i Ukośnik
        result += "*" 
        result += "/" 
        
    # 2. Dodajemy ostatnią, brakującą gwiazdkę (bez ukośnika)
    result += "*"
    
    return result
if __name__ == "__main__":
   print(f"Wypisz : {f(20)}")
