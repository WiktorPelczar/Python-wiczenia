def f(liczba):
    total_sum = 0
    liczba = str(liczba)
    for i in liczba:
        i = int(i)
        if i % 2 == 1 or i == 1:
            total_sum += i
        else: 
            total_sum = total_sum
    return total_sum

if __name__ == "__main__":
    print(f"Wynik to : {f(1352468093)}")
