# Task 3: Fibonacci Series (Simple while loop)
print("Task 3: Fibonacci Series (while loop)")
terms = int(input("Enter number of Fibonacci terms: "))

a = 0
b = 1
count = 0

while count < terms:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    count += 1

print("\n")