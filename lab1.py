#p1

import math

word = input("Enter a word: ")
vowels = "aeiouAEIOU"
result = ""

for letter in word:
    if letter not in vowels:
        result += letter

print("Result:", result)


#p2

shape = input("Enter shape (t,r,c): ")

if shape == "t":
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))
    area = 0.5 * base * height

elif shape == "r":
    width = float(input("Enter width: "))
    height = float(input("Enter height: "))
    area = width * height

elif shape == "c":
    radius = float(input("Enter radius: "))
    area = math.pi * radius ** 2

print("Area =", area)


#p3

n = int(input("Enter number: "))

for i in range(1, n+1):
    spaces = n - i
    stars = i
    print(" " * spaces + "*" * stars)