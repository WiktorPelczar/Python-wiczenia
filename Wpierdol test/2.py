def f(a,b,c):
    if (a+b)%2 != 0:
        return False
    if c % 2 != 1:
        return False
    
    return True

if __name__ == "__main__":
    print(f"Dla liczb 2,3,5 wynik to : {f(2,2,6)}")
