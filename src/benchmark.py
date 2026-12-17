import time
from main import CircularQueue


def optimized_solution(n):
    # Array for payment tracking
    payments = [False] * n

    # Circular queue for beneficiary order
    queue = CircularQueue(list(range(n)))

    for i in range(n):
        payments[i] = True

    # Check completion using a counter
    paid_count = n
    all_paid = paid_count == n

    if all_paid:
        queue.rotate()

    return queue.display()


def naive_solution(n):
    # Naive payment tracking
    payments = [False] * n

    for i in range(n):
        payments[i] = True

        # Repeatedly scan all members
        all_paid = all(payments)

        # Repeatedly sort beneficiary order
        beneficiaries = list(range(n))
        beneficiaries.sort()

    return beneficiaries


def measure(function, n, repetitions=100):
    start = time.perf_counter()

    for _ in range(repetitions):
        function(n)

    end = time.perf_counter()

    return (end - start) * 1000 / repetitions


def main():
    sizes = [12, 120, 1200]

    print("\nNJANGI PERFORMANCE MEASUREMENTS")
    print("--------------------------------")
    print("Members | Optimized (ms) | Naive (ms)")

    for n in sizes:
        optimized_time = measure(optimized_solution, n)
        naive_time = measure(naive_solution, n)

        print(
            f"{n:7} | "
            f"{optimized_time:14.6f} | "
            f"{naive_time:10.6f}"
        )


if __name__ == "__main__":
    main()