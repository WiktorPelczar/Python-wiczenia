def f(number, even):
    sum_1 = 0
    number = str(number)
    

    for i in number:
     i = int(i)
     if even == True and i % 2 == 0:
        sum_1 += i
     elif even == False and i % 2 == 1:
          sum_1 += i
    return sum_1

if __name__ == "__main__":
   print(f"Wynik to : {f(3124, True)}")