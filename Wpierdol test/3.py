def f(nr):
    
     
      kod_1 = nr [:3]
      kod_2 =  9 * '#'
      kod_3 = nr [-1:]

      kod_full = kod_1 + kod_2 + kod_3
      return kod_full

if __name__ == "__main__":
      print(f"Numer seryjny to : {f('12544395834839658765985464')}")
