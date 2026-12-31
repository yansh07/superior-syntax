# import asyncio
# import time

# async def worker(task_id: int):
#     start = time.perf_counter()
#     print(f"Task {task_id} start")
#     await asyncio.sleep(2)
#     end = time.perf_counter()
#     print(f"Task {task_id} end ({end - start:.2f}s)")
#     return task_id

# async def main():
#     t0 = time.perf_counter()
#     results = await asyncio.gather(worker(1), worker(2), worker(3))
#     print(f"Done {results} in {time.perf_counter() - t0:.2f}s")

# asyncio.run(main())

import asyncio
import time

async def worker(task_id: int):
    start = time.perf_counter()
    print(f"Task {task_id} start")
    time.sleep(2)
    end = time.perf_counter()
    print(f"Task {task_id} end ({end - start:.2f}s)")
    return task_id

async def main():
    t0 = time.perf_counter()
    results = await asyncio.gather(worker(1), worker(2), worker(3))
    print(f"Done {results} in {time.perf_counter() - t0:.2f}s")

asyncio.run(main())

# Pehla run (2.00s): Teeno workers ne ek saath alarm/token le liya aur bola, 
# "Jab 2 sec ho jayein tab mujhe bula lena." Beech ke 2 sec mein event loop free tha, 
# isliye Task 1, 2, 3 sab ek saath wait kar paaye.

# Doosra run (6.00s): Task 1 ne event loop ki chair pe baith kar gate lock kar liya. 
# Task 2 aur 3 bahar khade rahe. 2 sec baad Task 1 nikla, tab Task 2 ne gate lock kiya, 
# phir Task 3 ne. Isliye 2 + 2 + 2 = 6.00s.