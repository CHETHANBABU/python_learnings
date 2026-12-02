#arithmetic operators
a=10
b=3
print('Addition:', a + b)
print('Subtraction:', a - b)
print('Multiplication:', a * b)
print('Division:', a / b)
print('Floor Division:', a // b)
print('Modulus:', a % b)
print('Exponentiation:', a ** b)
print('Operator Precedence:', 2 + 3 * 4) # multiplication has higher precedence than addition

#logical operators
x=True
y=False
print('Logical AND:', x and y)
print('Logical OR:', x or y)
print('Logical NOT:', not x)

#logical operators with comparison
a=10
b=5
print('a > b and a < 20:', a > b and a < 20)
print('a > b or a < 20:', a > b or a < 20)
print('not (a > b):', not (a > b))
print('a == b:', a == b)
print('a != b:', a != b)
print('a >= b:', a >= b)
print('a <= b:', a <= b)
print('a > b:', a > b)
print('a < b:', a < b)
print('a is b:', a is b)
print('a is not b:', a is not b)
print('a in [1, 2, 3, 4, 5]:', a in [1, 2, 3, 4, 5])
print('a not in [1, 2, 3, 4, 5]:', a not in [1, 2, 3, 4, 5])
print('a is not None:', a is not None)
print('a is None:', a is None)

#operator precedence
x=10
y=5
z=2
result1=x + y * z
result2=(x + y) * z
print('Result 1:', result1)
print('Result 2:', result2)