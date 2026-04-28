def calculate_statistics(numbers):
    """
    Calcula estatísticas básicas de uma lista de números.

    Args:
        numbers (list): Lista de números.

    Returns:
        tuple: (total, média, máximo, mínimo)
    """
    total = 0
    for num in numbers:
        total += num
    average = total / len(numbers)
    maximum = numbers[0]
    minimum = numbers[0]
    for num in numbers:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num
    return total, average, maximum, minimum

# Lista de exemplo
sample_numbers = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
total_sum, average_value, max_value, min_value = calculate_statistics(sample_numbers)
print("Total:", total_sum)
print("Média:", average_value)
print("Maior:", max_value)
print("Menor:", min_value)