numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# находим сумму всех чисел, кроме пропуска (None)
total = 0
for num in numbers:
    if num is not None:
        total += num

# считаем среднее: сумму делим на количество элементов (включая пропуск)
average = total / len(numbers)

# находим, где стоит None, и заменяем его на среднее
missing_index = numbers.index(None)
numbers[missing_index] = average

print("Измененный список:", numbers)
