
def bubble_sort_inverted(numbers):
    n = len(numbers)

    for i in range(n):
        for j in range(n - 1, i, -1):
            if numbers[j] < numbers[j - 1]:
                numbers[j], numbers[j - 1] = numbers[j - 1], numbers[j]

    return numbers


if __name__ == "__main__":
    numbers = [5, 3, 8, 1, 2]

    print("Original list:", numbers)
    print("Sorted list:", bubble_sort_inverted(numbers))
