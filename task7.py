import time

numbers = list(map(int, input("Введіть елементи списку через пробіл: ").split()))

# Кращий випадок: шукане число перше
print("Кращий випадок:\n")
search_number = numbers[0]
count = 0

for i in range(len(numbers)):
    count += 2                      # перевірка умови циклу + доступ до numbers[i]
    if numbers[i] == search_number:
        print("Шукане число знайдено за індексом:", i)
        break

print("Виконано дій:", count)

time_start = time.perf_counter()
for i in range(len(numbers)):
    if numbers[i] == search_number:
        time_end = time.perf_counter()
        time_took = time_end - time_start
        print("Зайняло часу (мс):", time_took * 1000)
        break

# Середній випадок
print("\nСередній випадок:\n")
search_number = numbers[len(numbers) // 2]
count = 0

for i in range(len(numbers)):
    count += 2
    if numbers[i] == search_number:
        print("Шукане число знайдено за індексом:", i)
        break

print("Виконано дій:", count)

time_start = time.perf_counter()
for i in range(len(numbers)):
    if numbers[i] == search_number:
        time_end = time.perf_counter()
        time_took = time_end - time_start
        print("Зайняло часу (мс):", time_took * 1000)
        break

# Гірший випадок
print("\nГірший випадок:\n")
search_number = numbers[-1]
count = 0

for i in range(len(numbers)):
    count += 2
    if numbers[i] == search_number:
        print("Шукане число знайдено за індексом:", i)
        break

print("Виконано дій:", count)

time_start = time.perf_counter()
for i in range(len(numbers)):
    if numbers[i] == search_number:
        time_end = time.perf_counter()
        time_took = time_end - time_start
        print("Зайняло часу (мс):", time_took * 1000)
        break
