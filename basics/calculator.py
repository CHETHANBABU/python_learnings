price = 50
tax_total = 100 * 1.18
print(price + tax_total)

print(3 * 'un' + 'ium')
print('Py' 'thon')

word = 'Python'
print(word[0], word[-1], word[-6], word[2:5], word[4:], word[:3])

squares = [1, 4, 9, 16, 25]
print(squares)

squares += [36, 49]
print(squares)

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
print('Letters:', letters)

# replace some values
letters[2:5] = ['C', 'D', 'E']
print('Replace', letters)

shallow_letters = letters[2:5]
print('Copied range:', shallow_letters)

# now remove them
letters[2:5] = []
print('After remove:', letters)

# clear the list by replacing all the elements with an empty list
letters[:] = []
print('Final list:', letters)