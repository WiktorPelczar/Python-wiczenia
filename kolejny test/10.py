def f(x, y):
    count = 0
    for i in range(x,y):
        i = int(i)
        if i < 0 and i % 2 == 0 and i != 0:
            count += 1
    return count
    
if __name__ == "__main__":
    print(f"W tym przedziale jest tyle numerów parzystych ujemnych : {f(-90,20)}")