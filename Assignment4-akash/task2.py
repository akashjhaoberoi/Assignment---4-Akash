## Task 2: Read File in Different Ways

# Using read()
with open("sales_data.txt", "r") as file:
    data = file.read()

print("Using read():")
print(data)

# Using readline()
with open("sales_data.txt", "r") as file:
    first_line = file.readline()

print("\nUsing readline():")
print(int(first_line))

# Using readlines()
with open("sales_data.txt", "r") as file:
    lines = file.readlines()

sales_list = []

for line in lines:
    sales_list.append(int(line.strip()))

print("\nUsing readlines():")
print(sales_list)