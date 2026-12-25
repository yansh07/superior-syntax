import time

class Timer:
    """Context manager to measure and print the elapsed time of a code block."""

    def __init__(self, label: str = "Block"):
        self.label = label
        self.start_time = None
        self.elapsed = None

    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = time.perf_counter()
        self.elapsed = end_time - self.start_time
        status = f"failed with {exc_type.__name__}" if exc_type else "completed"
        print(f"[{self.label}] {status} in {self.elapsed:.4f}s")
        return False


# print("--- Testing Normal Return ---")
# with Timer("Normal Task") as t:
#     time.sleep(0.15)
#     result = 42
# print(f"Result: {result}\n")

print("--- Testing ValueError Exception ---")
try:
    with Timer("Failing Task"):
        time.sleep(0.10)
        raise ValueError("Invalid input provided")
except ValueError as e:
    print(f"Caught expected error outside context: {e}")