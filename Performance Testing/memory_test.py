import tracemalloc

tracemalloc.start()

numbers = list(range(10000000))

result = [number * 2 for number in numbers]

current, peak = tracemalloc.get_traced_memory()

print(f"Current memory: {current / 1024 / 1024:.2f} MB")
print(f"Peak memory: {peak / 1024 / 1024:.2f} MB")

tracemalloc.stop()
