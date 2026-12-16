print('Hello, World!')

# data types in python
a=10
print(a)
print(type(a))
b=10.9
print(b)
print(type(b))
c='Hello'
print(c)
print(type(c))
item=['apple', 'banana', 'cherry']
print(item)
print(type(item))
currency={'name':'Bitcoin', 'symbol':'BTC', 'market_cap': 1000000000}
print(currency)
print(type(currency))
dict1={'name':'John', 'age':30, 'city':'New York'}
print(dict1)
print(type(dict1))
set1={'apple', 'banana', 'cherry'}
print(set1)
print(type(set1))
tuple1=('apple', 'banana', 'cherry')
print(tuple1)
print(type(tuple1))
boolean1=True
print(boolean1)
print(type(boolean1))

#Input from user
name=input('Enter your name: ')
print('Hello, ' + name + '!')
print('Your name has ' + str(len(name)) + ' characters.')
print('Your name in uppercase is: ' + name.upper())
age=int(input('Enter your age: '))
print(type(age))
print('You will be ' + str(age + 1) + ' years old next year.')

#type conversion
x=10
y=3.14
z='5'
print(type(x))
print(type(y))
print(type(z))
#convert int to float
x_float=float(x)
print(x_float)
print(type(x_float))
#convert float to int
y_int=int(y)
print(y_int)
print(type(y_int))
#convert string to int
z_int=int(z)
print(z_int)
print(type(z_int))