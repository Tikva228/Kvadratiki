print("Введите ширину:")
rows = int(input())
print("Введите длину:")
cols = int(input())

for row in range(rows):
    line = ""
    for col in range(cols):
        line += "O"
    print(line)