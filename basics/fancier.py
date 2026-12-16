name = "Chethan"
price = 1234.5678

print(f"Hello, {name}!")                 # Hello, Chethan!
print(f"Price: {price:.2f}")             # Price: 1234.57
print(f"Price: {price:,.2f}")            # Price: 1,234.57
print(f"{name=}")                        # name='Chethan'  (debugging aid)
print(f"{2 + 3 = }")                     # 2 + 3 = 5

print(f"{'left':<10}|")        # left      |
print(f"{'right':>10}|")       #      right|
print(f"{'center':^10}|")      #   center  |
print(f"{'pad':*^10}")         # ***pad****
print(f"{42:05d}")             # 00042
print(f"{0.256:.1%}")          # 25.6%
print(f"{255:b} {255:x} {255:o}")   # 11111111 ff 377

items = [("Pen", 3, 10.5), ("Notebook", 12, 45.0), ("Bag", 1, 899.99)]

print(f"{'Item':<10}{'Qty':>5}{'Price':>10}")
print("-" * 25)
for item, qty, price in items:
    print(f"{item:<10}{qty:>5}{price:>10.2f}")

print("{} scored {}".format("Asha", 95))          # Asha scored 95
print("{0} {1} {0}".format("a", "b"))             # a b a
print("{name} is {age}".format(name="Ravi", age=30))
print("%s scored %d" % ("Asha", 95))              # Asha scored 95 

s = "Hello\n"
print(str(s))       # Hello (plus a newline)
print(repr(s))      # 'Hello\n'

print("7".zfill(3))         # 007
print("hi".center(10, "-")) # ----hi----
print("hi".rjust(5))        #    hi

print("a", "b", "c", sep="-")     # a-b-c
print("loading", end="...")       # no newline at the end
print("done")                     # loading...done
