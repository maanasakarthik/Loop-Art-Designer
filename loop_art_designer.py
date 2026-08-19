print("=================================")
print("       LOOP ART DESIGNER")
print("=================================")
# CREATING A STAR PYRAMID

print("\n===== STAR PYRAMID PATTERN =====") 

rows = int(input("Enter number of rows for star pattern: "))

for i in range(rows):
    for j in range(i + 1):
        print("* ", end="")
    print()

# CREATING A FLOYD'S TRIANGLE

print("\n===== FLOYD'S TRIANGLE =====")

rows = int(input("Enter number of rows for Floyd's Triangle: "))
number = 1

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(number, end=" ")
        number += 1
    print()

# CREATING A DIAMOND NUMBER PATTERN

print("\n===== DIAMOND NUMBER PATTERN =====")

row_size = int(input("Enter number of rows for diamond pattern: "))

# Find the number of rows in half of the diamond
if row_size % 2 == 0:
    half_rows = row_size // 2
else:
    half_rows = row_size // 2 + 1

space = half_rows - 1

# Upper half of diamond

for i in range(1, half_rows + 1):

    # Print spaces
    for j in range(space):
        print(" ", end="")

    space -= 1
    number = 1

    # Print numbers
    for j in range(2 * i - 1):
        print(number, end="")
        number += 1
    print()

# Lower half of diamond
space = 1

for i in range(1, half_rows):

    # Print spaces
    for j in range(space):
        print(" ", end="")

    space += 1
    number = 1

    # Print numbers
    for j in range(1, 2 * (half_rows - i)):
        print(number, end="")
        number += 1

    print()

# Printing final message
print("\n=================================")
print("     LOOP ART DESIGN COMPLETE!")
print("=================================")
print("You created three patterns using nested loops!")