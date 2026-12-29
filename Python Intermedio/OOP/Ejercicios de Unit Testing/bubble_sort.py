def bubble_sort(list_to_sort):

    if not isinstance(list_to_sort, list):
        raise TypeError("The parameter must be a list")

    for iteration in range(len(list_to_sort)):

        for index in range(len(list_to_sort) - 1):

            current_element = list_to_sort[index]
            next_element = list_to_sort[index + 1]

            print(f'-- Iteration {iteration}, Index {index}. Current element: {current_element}, Next element: {next_element}')

            if current_element > next_element:
                list_to_sort[index], list_to_sort[index + 1] = list_to_sort[index + 1], list_to_sort[index]

    return list_to_sort


# Small list
first_list_to_sort = [18, -11, 68, 6, 32, 53, -2]


# Large list (+100 elements)
second_list_to_sort = [
    47, 12, 89, 3, 65, 28, 91, 54, 7, 36,
    73, 19, 82, 41, 5, 96, 23, 68, 14, 57,
    31, 85, 9, 62, 44, 100, 16, 78, 2, 51,
    93, 26, 70, 11, 59, 34, 87, 20, 75, 6,
    49, 98, 17, 63, 38, 80, 1, 55, 29, 72,
    42, 95, 8, 66, 24, 83, 13, 50, 90, 32,
    76, 4, 61, 21, 88, 46, 10, 69, 35, 97,
    18, 53, 84, 27, 74, 40, 99, 15, 58, 30,
    67, 22, 92, 45, 79, 33, 56, 86, 25, 64,
    39, 94, 48, 71, 37, 81, 52, 43, 60, 77, 200, 300
]


# Empty list
third_list_to_sort = []


