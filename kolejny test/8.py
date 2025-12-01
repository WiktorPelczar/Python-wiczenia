def f(amount_to_pay):
    count = 0

    coin_5 = amount_to_pay // 5
    amount_to_pay %= 5
    count += coin_5

    coin_2 = amount_to_pay // 2
    amount_to_pay %= 2
    count += coin_2

    coin_1 = amount_to_pay // 1
    count += coin_1

    return count

if __name__ == "__main__":
    print(f"Z kwoty 23 zł wyda reszty : {f(2109)}")