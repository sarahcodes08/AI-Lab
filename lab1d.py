num = (1, 5, 10, -3, 8)
positive = True

for number in num:
    if number <= 0:
        positive = False
        break

if positive:
    print("All numbers are positive")
else:
    print("Some numbers are negative")
