import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def count_prime(start, end):
    count = 0
    for num in range(start, end):
        if num < 2:
            continue

        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
    return count

def run_benchmark():
    chunks = [
        (1, 250_000),
        (250_000, 500_000),
        (500_000, 750_000),
        (750_000, 1_000_000)
    ]

    #baseline - 1 thread squential
    start_time = time.perf_counter()
    results_1 = [count_prime(s, e) for s, e in chunks]
    t1 = time.perf_counter() - start_time
    print(f"1 Thread:           {t1:.2f}s | Prime found: {sum(results_1)}")

    #4 threads - threadpool executor
    start_time = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        results_2 = list(executor.map(lambda p: count_prime(*p), chunks))
    t2 = time.perf_counter() - start_time
    print(f"4 Threads:          {t2:.2f}s | Prime found: {sum(results_2)}")

    #4 process - processpool executor
    start_time = time.perf_counter()
    starts, end = zip(*chunks)
    with ProcessPoolExecutor(max_workers=4) as executor:
        results_3 = list(executor.map(count_prime, starts, end))
    t3 = time.perf_counter() - start_time
    print(f"4. Processes:           {t3:.2f}s | Prime found: {sum(results_3)}")

if __name__ == "__main__":
    run_benchmark()