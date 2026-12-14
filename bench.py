
import random
import time

from algorithms import binary_search


def benchmark():
    sizes = [1000, 10000, 100000, 1000000]

    print("SEARCHING ALGORITHM BENCHMARK")
    print("-" * 65)
    print(f"{'Size':<12}{'List (s)':<15}{'Binary (s)':<15}{'Set (s)':<15}")

    for n in sizes:
        numbers = list(range(n))
        number_set = set(numbers)

        random.seed(42)
        targets = [random.randint(0, n - 1) for _ in range(500)]

        start = time.perf_counter()
        for target in targets:
            target in numbers
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            binary_search(numbers, target)
        binary_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            target in number_set
        set_time = time.perf_counter() - start

        print(
            f"{n:<12}"
            f"{list_time:<15.6f}"
            f"{binary_time:<15.6f}"
            f"{set_time:<15.6f}"
        )


if __name__ == "__main__":
    benchmark()
