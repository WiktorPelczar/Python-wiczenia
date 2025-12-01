def f(palindrom):
    odwrócony_p = palindrom[::-1]

    if palindrom == odwrócony_p:
      return True
    
    if palindrom != odwrócony_p:
       return False
    
if __name__ == "__main__":
   print(f"Wynik jest poprawny? : {f('21-12')}")