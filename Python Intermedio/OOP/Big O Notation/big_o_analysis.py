# Análisis de Algoritmos - Python Intermedio


# 1. Bubble Sort
# Big O: O(n^2)
# Tiene dos ciclos for anidados.
# Ambos dependen del tamaño de la lista, por lo que la cantidad
# de operaciones aumenta de forma cuadrática.


# 2. print_numbers_times_2
# Big O: O(n)
# Tiene un ciclo for que recorre todos los elementos de la lista.
# La cantidad de iteraciones depende del tamaño de la lista.


# 3. check_if_lists_have_an_equal
# Big O: O(n * m)
# Tiene dos ciclos for anidados que recorren dos listas diferentes.
# n representa el tamaño de list_a y m representa el tamaño de list_b.
# Si ambas listas tienen el mismo tamaño, la complejidad es O(n^2).


# 4. print_10_or_less_elements
# Big O: O(1)
# El ciclo for ejecuta como máximo 10 iteraciones.
# La cantidad de iteraciones no aumenta aunque la lista sea más grande.


# 5. generate_list_trios
# Big O: O(n * m * p)
# Tiene tres ciclos for anidados que recorren tres listas diferentes.
# n, m y p representan el tamaño de cada lista.
# Si las tres listas tienen el mismo tamaño, la complejidad es O(n^3).