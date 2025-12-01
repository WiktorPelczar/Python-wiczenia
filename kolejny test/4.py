def f(letter):
    count = 0

    for i in letter:
        if 'e' in i:
         count += 1
    return count

if __name__ == "__main__":
   letter = 'Elektroniwa elektryzujące energię'
   print(f"W tym zdaniu jest {f(letter)} 'e' ")
   


   