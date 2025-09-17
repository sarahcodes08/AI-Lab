numbers = []

while True:
    user_input = input("Enter an integer (or type 'no' to stop): ")
    if user_input.lower() == 'no':
        break
    try:
        number = int(user_input)
        numbers.append(number)
    except ValueError:
        print("Invalid input. Please enter an integer or 'no'.")

all_prime = True
for number in numbers:
    if number <= 1:
        all_prime = False
        break
    # Check for primality without using a function
    is_prime = True
    i = 2
    while i * i <= number:
        if number % i == 0:
            is_prime = False
            break
        i += 1
    if not is_prime:
        all_prime = False
        break

if all_prime:
    print("All numbers in the list are prime.")
else:
    print("Not all numbers are prime.")
