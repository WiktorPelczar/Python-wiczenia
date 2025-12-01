def f(n, x, y):
    
    if n >= x and n <= y:
        return 'Yes'
    else:
        return 'No'
    
if __name__ == "__main__":
    print(f"Liczba 7 jest w zasięgu <1,6> : {f(7,0,90)}")