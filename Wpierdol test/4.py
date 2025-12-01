def f(tekst):

    total_count = 0

    for znak in tekst:
        if znak >= '0' and znak <= '9':
          total_count += 1
     

    return total_count   
        
if __name__ == "__main__":
   print(f"Liczba wystąpiła : {f('457ffhdhft6')} razy")
        

    
 