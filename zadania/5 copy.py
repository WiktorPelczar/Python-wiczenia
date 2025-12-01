def f(name):
    # 1. Podziel na listę słów
    slowa = name.split()
    
    # 2. Inicjacja pustego wyniku
    akronim = ""
    
    # 3. Pętla i sklejanie
    for slowo in slowa:
        # Weź pierwszą literę i zamień ją na dużą
        litera = slowo[0].upper()
        
        # Doklej ją do wyniku
        akronim = akronim + litera
        
    # 4. Zwróć wynik
    return akronim


if __name__ == "__main__":
    # Testy
    print(f"Wynik f('Internet of Things'): {f('Internet of Things')}") # Oczekiwano: IoT
    print(f"Wynik f('hello world'): {f('hello world')}") # Oczekiwano: HW