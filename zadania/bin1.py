
def f_zip(zip_code):
    # 1. Sprawdzenie DŁUGOŚCI
    if len(zip_code) != 6:
        return False 
        
    # 2. Sprawdzenie ZERA NA POCZĄTKU
    if zip_code[0] == '0':
        return False 
        
    # 3. Sprawdzenie MYŚLNIKA
    if zip_code[2] != '-':
        return False 
        
    # 4. Sprawdzenie CYFR
    if not zip_code[:2].isdigit() and zip_code[-3:].isdigit():
        return False
        
    # 5. Jeśli test cyfr zawiódł
    return True

if __name__ == "__main__":
    # --- Poprawione cudzysłowy i pełny blok testowy ---
    
    # Test 1: Prawidłowy kod (Powinno zwrócić True)
    print(f"Test '12-342' jest poprawny? : {f_zip("923-342")}") 
    
    # Test 2: Błąd z zerem na początku (Powinno zwrócić False)
    print(f"Test '01-234' jest poprawny? : {f_zip("01-234")}")