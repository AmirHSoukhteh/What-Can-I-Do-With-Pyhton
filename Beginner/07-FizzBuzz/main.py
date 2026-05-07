for i in range(1, 101):
    if i%15 == 0:
        print("FizzFuzz")
    elif i%5 == 0:
        print("Fuzz")
    elif i%3 == 0:
        print("Fizz")
    else:
        print(i)