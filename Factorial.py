# Task 2: Factorial Calculator
print("Task 2: Factorial Calculator")
num = int(input("Enter a number to calculate factorial: "))
factorial = 1
i = 1

while i <= num:
    factorial = factorial * i
    i += 1

print("Factorial of", num, "is", factorial)

print("\n")