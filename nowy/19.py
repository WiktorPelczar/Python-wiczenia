def f(number):
    count = 0
    number = str(number)
    for i in number:
        if number.count(i) > 1:
            i = int(i)
            count += i
    return count
    
print(f"wynik : {f('11134')}")