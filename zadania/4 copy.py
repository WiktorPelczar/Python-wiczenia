def f(amount_to_pay):
    total_coins = 0

    coin_5 = amount_to_pay // 5
    total_coins = total_coins + coin_5
    amount_to_pay %= 5 

    coin_2 = amount_to_pay // 2
    total_coins += coin_2
    amount_to_pay %= 2

    coin_1 = amount_to_pay // 1
    total_coins += coin_1

    return total_coins

if __name__ == "__main__":
    print(f"Minimalna liczba monet to: {f(93)}")
