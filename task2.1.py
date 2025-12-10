arr = list(map(int, input("Введіть елементи масиву через пробіл: ").split()))

def bubble_sort(a):
    n = len(a)
    for i in range(n - 1):
        comparisons = 0  
        swaps = 0        
        for j in range(n - 1 - i):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
        print(f"Прохід {i + 1}: масив = {a}, порівнянь = {comparisons}, обмінів = {swaps}")

bubble_sort(arr)
print("Відсортований масив:", arr)

input()
