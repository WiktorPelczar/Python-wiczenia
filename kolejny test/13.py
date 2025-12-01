def f(n):
    wynik = ""
  
    for i in range(1,n+1):
         i = str(i)
         wynik += i
    return wynik

if __name__ == "__main__":
     print(f"Wynik to : {f(12)}")

         

        