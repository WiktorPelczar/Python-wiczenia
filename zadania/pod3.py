def f(number):
    number_1 = str(number)
    total_sum = 0

    for znak_1 in number_1:
        znak = int(znak_1)
    if znak % 3 == 0:
        total_sum += znak

    return total_sum

if __name__ == "__main__":
  print(f"Wynik to : {f(718369)}")


   
