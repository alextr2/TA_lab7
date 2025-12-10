arr = list(map(int, input("Введіть елементи масиву через пробіл: ").split()))

def insertion_sort(a):
    n = len(a)
    for i in range(1, n):
        key = a[i]
        j = i - 1
        comparisons = 0  
        swaps = 0       
        while j >= 0 and a[j] > key:
            comparisons += 1
            a[j + 1] = a[j]
            j -= 1
            swaps += 1
        if j >= 0:
            comparisons += 1
        a[j + 1] = key
        print(f"Крок {i}: масив = {a}, порівнянь = {comparisons}, обмінів = {swaps}")

insertion_sort(arr)
print("Відсортований масив:", arr)

input()
