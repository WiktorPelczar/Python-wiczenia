def f(rok):
    
     if rok % 400 == 0:
       return True
     
     elif rok % 100 == 0:
       return False
     elif rok % 4 == 0:
      return True
    
     else:
       return False
    

if __name__ == "__main__":
   print(f"Rok jest przestępny : {f(800)}")