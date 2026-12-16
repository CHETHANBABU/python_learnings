# "w" creates the file or overwrites it
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("First line\n")
    f.write("Second line\n")

# "a" appends to the end
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("Third line\n")

# write several lines at once (you must add \n yourself)
lines = ["Apple\n", "Banana\n", "Cherry\n"]
with open("notes.txt", "a", encoding="utf-8") as f:
    f.writelines(lines)

# print() can write to a file too
with open("notes.txt", "a", encoding="utf-8") as f:
    print("Hello", "file", file=f)

# the whole file as one string
with open("notes.txt", encoding="utf-8") as f:
    content = f.read()
print(content)

# one line at a time (best for big files)
with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.rstrip())      # rstrip removes the trailing \n

# all lines as a list
with open("notes.txt", encoding="utf-8") as f:
    lines = f.readlines()         # ['Apple\n', 'Banana\n', 'Cherry\n']
    # or: [line.strip() for line in f]

try:
    with open("missing.txt", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("That file doesn't exist.")