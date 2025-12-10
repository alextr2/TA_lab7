import time

numbers = list(map(int, input("Введіть елементи масиву через пробіл: ").split()))

count = 0
max_value = numbers[0]
count += 1

for number in numbers:
    count += 2             
    if number > max_value:
        max_value = number
        count += 1

print("Виконано дій:", count)
print("Найбільше число:", max_value)

start_timer = time.perf_counter()
max_value = numbers[0]

for number in numbers:
    if number > max_value:
        max_value = number

end_timer = time.perf_counter()

time_took = end_timer - start_timer
print("Зайняло часу (мс):", time_took * 1000)
