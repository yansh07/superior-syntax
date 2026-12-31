import queue
import threading
import time

SENTINEL = None

def producer(q: queue.Queue, items: list[str]) -> None:
    for item in items:
        print(f"[producer] sending {item}")
        q.put(item)
        time.sleep(0.2)
    q.put(SENTINEL) #clean shutdown signal
    print("[producer] done")

def consumer(q: queue.Queue) -> None:
    while True:
        item = q.get()
        try:
            if item is SENTINEL:
                print("[consumer] sentinel received, shutting down")
                break
            print(f"[consumer] processing {item}")
            time.sleep(0.35)
        finally:
            q.task_done() #har get() ke saath jaruri

def main() -> None:
    q: queue.Queue[str | None] = queue.Queue(maxsize=5)
    jobs = ["job-1", "job-2", "job-3", "job-4"]

    t_prod = threading.Thread(target=producer, args=(q, jobs), name="Producer")
    t_cons = threading.Thread(target=consumer, args=(q,), name="Consumer")

    t_cons.start()
    t_prod.start()

    t_prod.join()
    q.join()
    t_cons.join()
    print("[main] clean shutdown complete")

if __name__=="__main__":
    main()