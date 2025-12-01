def f(n1,n2,n3):
    if n1 >= 0 and n2 >= 0 and n3 >= 0:
        return False
    return True


    
if __name__ == "__main__":
    print(f"Liczby są poprawne? : {f(-70,0,0)}")