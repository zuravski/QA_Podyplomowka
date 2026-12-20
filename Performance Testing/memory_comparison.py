import tracemalloc


def create_list(count):
    return [number for number in range(count)]


def create_generator(count):
    return (number for number in range(count))


def measure_memory(function, count):
    tracemalloc.start()

    result = function(count)

    current, peak = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    return result, current, peak


count = 1000000

list_result, list_current, list_peak = measure_memory(
    create_list, count
)

generator_result, generator_current, generator_peak = measure_memory(
    create_generator, count
)

print("List:")
print(f"Current: {list_current / 1024 / 1024:.2f} MB")
print(f"Peak: {list_peak / 1024 / 1024:.2f} MB")

print("\nGenerator:")
print(f"Current: {generator_current / 1024 / 1024:.2f} MB")
print(f"Peak: {generator_peak / 1024 / 1024:.2f} MB")
