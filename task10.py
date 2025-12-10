import time

rows = int(input("Кількість рядків: "))
cols = int(input("Кількість стовпців: "))

print("\nВведіть елементи першої матриці пострічково (через пробіл):")
matrix1 = []
for i in range(rows):
    row = list(map(int, input(f"Рядок {i + 1}: ").split()))
    matrix1.append(row)

print("\nВведіть елементи другої матриці пострічково (через пробіл):")
matrix2 = []
for i in range(rows):
    row = list(map(int, input(f"Рядок {i + 1}: ").split()))
    matrix2.append(row)

matrix3 = []
count = 0

for i in range(len(matrix1)):
    row = []
    count += 2                      
    for j in range(len(matrix1[i])):
        row.append(matrix1[i][j] + matrix2[i][j])
        count += 1                  
    matrix3.append(row)
    count += 1                      

print("\nРезультат сумування (матриця 3):")
for i in range(len(matrix3)):
    print(matrix3[i])

print("Виконано дій:", count)

start_time = time.perf_counter()
matrix3_time = []

for i in range(len(matrix1)):
    row = []
    for j in range(len(matrix1[i])):
        row.append(matrix1[i][j] + matrix2[i][j])
    matrix3_time.append(row)

end_time = time.perf_counter()
print("Зайняло часу (мс):", (end_time - start_time) * 1000)
