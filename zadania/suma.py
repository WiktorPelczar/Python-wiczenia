def f(number, even_pos):
    number_1 = str(number)
    total_sum = 0

    for i in number_1:
        i = int(number_1)

    if even_pos == True and i[i % 2 == "0"]:
        total_sum += i

    if even_pos == False and i[i % 2 == "1"]:
        total_sum += i

    return total_sum

if __name__ == "__main__":
    print(f"Suma liczb jest równa : {f(2031, True)}")

        
