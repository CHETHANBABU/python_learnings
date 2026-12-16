# Create a sample collection
users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}

# Strategy:  Iterate over a copy
for user, status in users.copy().items():
    if status == 'inactive':
        del users[user]

print(users)  # Output: {'Hans': 'active', '景太郎': 'active'}

# Strategy:  Create a new collection
active_users = {}
for user, status in users.items():
    if status == 'active':
        active_users[user] = status
print(active_users)  # Output: {'Hans': 'active', '景太郎': 'active'}

print(dict.fromkeys(['Hans', 'Éléonore', '景太郎'], 'inactive'))
print(users)

# Demonstrate the range() function
print("Demonstrate the range() function:")
print(list(range(5, 10)))
print(list(range(0, 10, 3)))
print(list(range(-10, -100, -30)))

a = ['Mary', 'had', 'a', 'little', 'lamb']
for i in range(len(a)):
    print(i, a[i])