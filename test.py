task_numbers = [12, 7, 9, 3, 5, 4, 8]

def sum_list(numbers):
    if not numbers:
        return 0
    print(f"Пам'ятаємо число:{numbers[0]}, залишилося {numbers[1:]}")
    return numbers[0] + sum_list(numbers[1:])

print(sum_list(task_numbers))