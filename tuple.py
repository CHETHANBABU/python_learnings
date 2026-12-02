# tuple basics
t = (1, 2, 3)
print(t)  # (1, 2, 3)
print(t[0])  # 1
print(t[1])  # 2
print(t[2])  # 3

a, b = 10, 20
print(a, b)        # 10 20

#swapping
print("Swapping values:")
a, b = b, a
print(a, b)        # 20 10

a, b = b, a + b
print(a, b)        # 10 30

# What goes wrong with separate statements
a, b = 2, 3
a = b          # a is now 3
b = a + b      # uses the NEW a: 3 + 3 = 6
print(a, b)    # 3 6   (not 3 5!)

# Tracing the fibonacci sequence
print("Fibonacci sequence:")
a, b = 0, 1
for _ in range(6):
    print(a, b)
    a, b = b, a + b

# Rotating values
a, b, c = 1, 2, 3
print(a, b, c)     # 1 2 3
a, b, c = b, c, a
print(a, b, c)     # 2 3 1

# Default behavior (newline after each print):
print("Default behavior (newline after each print):")
for a in [1, 2, 3]:
    print(a)

# With end=' ' (space instead of newline):
print("With end=' ' (space instead of newline):")
for a in [1, 2, 3]:
    print(a, end=' ')
print()

# With end=', ' (comma and space instead of newline):
print("With end=', ' (comma and space instead of newline):")
for a in [1, 2, 3]:
    print(a, end=', ')
print()

# With end='' (no space or newline):
print("With end='' (no space or newline):")
for a in [1, 2, 3]:
    print(a, end='')
print()

# With sep='^' (caret instead of space):
print("With sep='^' (caret instead of space):")
print(1, 2, 3, sep='^', end='!\n')