# 1 Character Locator
text = input("Enter text: ")
letter = input("Enter letter: ")

positions = []

for i in range(len(text)):
    if text[i] == letter:
        positions.append(i)

print(positions)


# 2 Multiplication Table
n = int(input("Enter number: "))
table = []

for i in range(1, n+1):
    row = []
    for j in range(1, i+1):
        row.append(i*j)
    table.append(row)

print(table)


# 3 Dictionary from names
names = ["ahmed", "sayed", "ibrahim"]

result = {}

for name in names:

    first_letter = name[0]

    if first_letter not in result:
        result[first_letter] = []

    result[first_letter].append(name)

print(result)