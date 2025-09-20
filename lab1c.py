input = input("Enter a string: ")
vowels = "aeiouAEIOU"

string = ""
for char in input:
    if char not in vowels:
        string += char

print(f"String after removing vowels: {string}")
