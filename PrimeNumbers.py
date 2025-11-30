lower = int(input("Enter the lower limit"))
upper = int(input("Enter the upper limit"))
for number in range(lower, upper+1):
    for divisor in range (2, number):
        if number % divisor == 0:
            break
    else:
        print(number)