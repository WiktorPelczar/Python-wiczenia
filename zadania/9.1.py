def f(text):
    # 1. Czyszczenie i normalizacja: 
    # Zmieniamy na małe litery ORAZ usuwamy wszystkie spacje.
    # To naprawia błąd przypisania (zapisujemy NOWY, czysty string)
    czysty_oryginal = text.lower().replace(' ', '')
    
    # 2. Porównanie: Sprawdzamy, czy czysty oryginał jest równy swojej odwróconej wersji
    # Ta linia zwraca od razu True lub False.
    return czysty_oryginal == czysty_oryginal[::-1]

if __name__ == "__main__":
    # Test 1: Prawidłowy palindrom (ignoruje spacje i wielkie litery)
    print(f"Test 'Kobyła ma mały bok': {f('Kobyła ma mały bok')} (Oczekiwano: True)") 
    
    # Test 2: Palindrom numeryczny
    print(f"Test '12 1': {f('12 1')} (Oczekiwano: False)")