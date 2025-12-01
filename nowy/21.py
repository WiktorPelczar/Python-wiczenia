def f(n1,n2,n3):
        wynik = 0
   
        if n1 > n2 > n3:
         wynik += n1 - n3
        
        elif n2 > n1 > n3:
         wynik += n2 - n3
        
        elif n3 > n2 > n1:
         wynik += n3 - n1

        
        elif n1 > n3 > n2:
         wynik += n1 - n2
        
        elif n2 > n3 > n1:
         wynik += n2 - n1
        
        elif n3 > n1 > n2:
         wynik += n3 - n2
        
        return wynik

print(f"{f(50,3,6)}")

        