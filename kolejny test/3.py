def month(n):
    # Lista jest poprawna, dodano pusty element, aby indeks 1 = Styczeń
    months = ['', 'January', 'February', 'March', 'April',
              'May', 'June', 'July', 'August', 'September',
              'October', 'November', 'December']
    
    if 1 <= n <= 12:
        # Zwrócenie elementu z listy, a nie wywołanie funkcji
        return months[n]
    else:
        return 'Invalid months number'

if __name__ == "__main__":
    # Blok testowy jest poprawny
    print(f"Miesiąc 5: {month(5)}")     # Oczekiwany wynik: May
    print(f"Miesiąc 12: {month(12)}")   # Oczekiwany wynik: December
    print(f"Miesiąc 0: {month(0)}")     # Oczekiwany wynik: Invalid months numbe

    