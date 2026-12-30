import asyncio

async def fetch_data(site):
    print(f"Starting {site}....")
    await asyncio.sleep(2)
    print(f"Finished {site}!")

async def main():
    await asyncio.gather(
        fetch_data("Site A"),
        fetch_data("Site B")
    )

asyncio.run(main())

# • When to use it: Massive I/O-bound tasks (e.g., handling 10,000 simultaneous web connections or API calls). 
# It uses way less memory than threading, though you have to write your code using special async and await keywords.
