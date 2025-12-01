def f(amount_to_pay):
    total_amount = 0

    total_5 = amount_to_pay // 5
    amount_to_pay += - total_5 * 5
    total_amount += total_5

    total_2 = amount_to_pay // 2
    amount_to_pay += - total_2 * 2
    total_amount += total_2

    total_1 = amount_to_pay // 1
    total_amount += total_1

    return total_amount


if __name__ == "__main__":
  print(f"Suma to : {f(33)}")