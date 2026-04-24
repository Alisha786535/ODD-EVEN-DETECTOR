try:
    n = int(input("Enter a Number: "))
    if n % 2 == 0:
        print(f"{n} is Even")
    else:
        print(f"{n} is Odd")
except ValueError:
    print("Please enter a valid integer!")