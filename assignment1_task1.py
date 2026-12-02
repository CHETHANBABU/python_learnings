# Ask for three numbers and print the largest one. 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

if num1 >= num2 and num1 >= num3:
    print("The largest number is:", num1)
elif num2 >= num1 and num2 >= num3:
    print("The largest number is:", num2)
else:
    print("The largest number is:", num3)

# Ask for three numbers by loop and print the largest one.
print("LOOP: Enter three numbers to find the largest one:")
largest = float('-inf')  # Initialize largest to negative infinity
for i in range(3):
    num = float(input(f"Enter number {i + 1}: "))
    if num > largest:
        largest = num
print("The largest number is:", largest)
