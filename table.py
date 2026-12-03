
# Program to print a multiplication table

num = int(input("Enter a number: "))

print("\nMultiplication Table of", num)
print("-" * 25)

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
