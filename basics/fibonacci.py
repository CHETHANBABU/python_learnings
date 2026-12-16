# Fibonacci series:
# the sum of two elements defines the next
a, b = 0, 1
while a < 10:
    print(a)
    a, b = b, a+b

# fibonacci end line
a, b = 0, 1
while a < 10:
    print(a, end=',')
    a, b = b, a+b

# skip the , on last number
print()
a, b = 0, 1
fib = []
while a < 1000:
    fib.append(a)
    a, b = b, a + b

print(*fib, sep=',')