stds = {
    "Sarah": 85,
    "Meryem": 92,
    "Fariah": 78,
    "Ramla": 95,
    "Serene": 88
}

print("Available students:")
for name in stds.keys():
    print(name)

std = input("\nEnter the name of the student to see their marks: ")
std.lower(0)
if std in stds:
    print(f"{std}'s marks: {stds[std]}")
else:
    print("Student not found in the record.")v
