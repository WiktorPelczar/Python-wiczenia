def f(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    
    a = 0 
    b = 1

    for i in range (3, n + 1):
        c = a + b
        a = b
        b = c

    return b
    
if __name__ == "__main__":
    print(f"Wynik dla f(5) to : {f(5)}")

