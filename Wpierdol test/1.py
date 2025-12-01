def f(code):
    if len(code) != 4:
     return False
    if code[::-1] != code:
       return False
    return True
if __name__ == "__main__":
     print(f"Wynik dla '99999' to : {f('99999')}")