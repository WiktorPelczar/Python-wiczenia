def f(detector):
    current_people = 0
    
    detector = str(detector)

    for i in detector:
        if i == '+':
            current_people += 1
        elif i == '-':
            current_people -= 1
    
        elif current_people < 3:
          return False

    return True
    

if __name__ == "__main__":
    x = '++-+++'
    wynik = f(x)
    print(f"Wynik jest : {wynik}")