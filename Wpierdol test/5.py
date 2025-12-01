def f(tekst):
    total_sum = 0
    count = 0
    for i in tekst:
      i = ord(i)
      count += 1
      total_sum += i
      
    full = total_sum/count
    if full <= 100:
         return False
    return True


if __name__ == "__main__":
   print(f"Wynik jest? : {f('abcd')}")

