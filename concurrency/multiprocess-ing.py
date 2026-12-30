import multiprocessing

def crunsh_numbers(number):
    result = sum(i * i for i in range(number))
    print(f"Done crunching {number}")

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=crunsh_numbers, args=(10_000_000,))
    p2 = multiprocessing.Process(target=crunsh_numbers, args=(10_000_000,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

# When to use it: CPU-bound tasks. This is heavy lifting where the computer isn't waiting on anything—it's 
# actively crunching numbers, editing videos, or training AI models.

