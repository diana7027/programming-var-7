def bubble_sort(arr):
    n = len(arr)    
    print(f"Исходный массив: {arr}\n")
    
    for i in range(n - 1):
        print(f"Проход {i + 1}:")
        swapped = False        
        for j in range(n - 1 - i):
            print(f"  Сравнение ({arr[j]} {arr[j + 1]}): ", end="")
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                print(f"{arr[j + 1]} <-> {arr[j]} -> {arr}")
                swapped = True
            else:
                print(f"обмена нет -> {arr}")        
        print(f"  Результат прохода {i + 1}: {arr}\n")
        
        if not swapped:
            print("Массив уже отсортирован. Досрочное завершение.")
            break    
    print(f"Отсортированный массив: {arr}")
    return arr


def main():
    text = input("Введите целые числа через пробел (10-15 элементов): ")
    parts = text.split()
    arr = [int(p) for p in parts]
    
    if len(arr) < 10 or len(arr) > 15:
        print(f"Предупреждение: в массиве {len(arr)} элементов (рекомендуется 10-15)")
    
    bubble_sort(arr)

if __name__ == "__main__":
    main()
