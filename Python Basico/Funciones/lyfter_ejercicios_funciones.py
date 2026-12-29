
# Exercise 1
def function_two():
    print("I am the second function")


def function_one():
    print("I am the first function")
    function_two()


# Exercise 2
secret = "Code"


def create_secret():
    global secret
    secret = secret + " " + "123"


def create_password():
    password = "Code 123"
    return password


# Exercise 3
def sum_list(my_list):
    total_sum = sum(my_list)
    return total_sum


# Exercise 4
def reverse_string(my_string):
    new_string = ""

    for i in range(len(my_string) - 1, -1, -1):
        new_string = new_string + my_string[i]

    return new_string


# Exercise 5
def count_case(text):
    upper_count = 0
    lower_count = 0

    for letter in text:
        if letter.isupper():
            upper_count = upper_count + 1
        elif letter.islower():
            lower_count = lower_count + 1

    print("There's", upper_count, "upper cases and", lower_count, "lower cases")


# Exercise 6
def sort_words(text):
    word_list = text.split("-")
    sorted_list = sorted(word_list)
    return "-".join(sorted_list)


# Exercise 7
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def filter_primes(number_list):
    primes = []

    for number in number_list:
        if is_prime(number):
            primes.append(number)

    return primes


if __name__ == "__main__":
    function_one()

    create_secret()
    print(secret)

    numbers = [4, 6, 2, 29]
    print(sum_list(numbers))

    print(reverse_string("Hola mundo"))

    count_case("I love Nación Sushi")

    final_result = sort_words(
        "python-variable-funcion-computadora-monitor"
    )
    print(final_result)

    my_list = [1, 4, 6, 7, 13, 9, 67]
    print(filter_primes(my_list))
