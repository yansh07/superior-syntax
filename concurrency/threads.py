import threading
import time

def fetch_date(site):
    print(f"Starting download from {site}....")
    time.sleep(2)
    print(f"Finished {site}!")


t1 = threading.Thread(target=fetch_date, args=("Site A",))
t2 = threading.Thread(target=fetch_date, args=("Site B",))

t1.start()
t2.start()

t1.join()
t2.join()

# When to use it: I/O-bound tasks (Input/Output). This means your code spends most of its time waiting—downloading 
# files, querying a database, or reading from a hard drive. While one chef waits for water to boil, 
# they hand the knife to another chef.