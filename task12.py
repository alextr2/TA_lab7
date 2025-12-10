import time

rows_a = int(input("Кількість рядків матриці A: "))
cols_a = int(input("Кількість стовпців матриці A: "))
rows_b = int(input("Кількість рядків матриці B: "))
cols_b = int(input("Кількість стовпців матриці B: "))

if cols_a != rows_b:
    print("Множення неможливе: стовпців A має бути стільки ж, скільки рядків B.")
else:
    print("\nВведіть елементи матриці A пострічково (через пробіл):")
    A = []
    for i in range(rows_a):
        row = list(map(int, input(f"Рядок {i + 1} A: ").split()))
        A.append(row)

    print("\nВведіть елементи матриці B пострічково (через пробіл):")
    B = []
    for i in range(rows_b):
        row = list(map(int, input(f"Рядок {i + 1} B: ").split()))
        B.append(row)

    C = []
    count = 0

    for i in range(rows_a):
        row = []
        count += 2                      
        for j in range(cols_b):
            count += 1                  
            sum_elem = 0
            for k in range(cols_a):
                sum_elem += A[i][k] * B[k][j]
                count += 2              
            row.append(sum_elem)
            count += 1                  
        C.append(row)
        count += 1               

    print("\nРезультат множення (матриця C):")
    for row in C:
        print(row)

    print("Виконано дій:", count)

    start_time = time.perf_counter()
    C_time = []

    for i in range(rows_a):
        row = []
        for j in range(cols_b):
            sum_elem = 0
            for k in range(cols_a):
                sum_elem += A[i][k] * B[k][j]
            row.append(sum_elem)
        C_time.append(row)

    end_time = time.perf_counter()
    print("Зайняло часу (мс):", (end_time - start_time) * 1000)
