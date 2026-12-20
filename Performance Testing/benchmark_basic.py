import timeit
import numpy as np


def square_python(numbers):
    results = []

    for number in numbers:
        results.append(number ** 2)

    return results


def square_numpy(numbers):
    return numbers ** 2


count = 1000000

numbers_list = list(range(count))
numbers_array = np.arange(count)

python_time = timeit.timeit(
    lambda: square_python(numbers_list),
    number=1000
)

numpy_time = timeit.timeit(
    lambda: square_numpy(numbers_array),
    number=1000
)

print(f"Python loop: {python_time:.6f} seconds")
print(f"NumPy: {numpy_time:.6f} seconds")

python_result = square_python(numbers_list)
numpy_result = square_numpy(numbers_array)

print(f"Results are equal: {np.array_equal(python_result, numpy_result)}")
