from pathlib import Path

def chunked_lines(file_path: str | Path, n: int):
    if n <= 0:
        return ValueError("Batch size must be greater than 0")

    source = Path(file_path)
    if not source.is_file():
        raise FileNotFoundError(f"File not found at: {source}")

    with source.open("r", encoding="utf-8") as src:
        batch = []
        for line in src:
            batch.append(line.rstrip("\n"))
            if len(batch) == n:
                yield batch
                batch = []
        if batch:
            yield batch

gen = chunked_lines("exercises/test.txt", n=23)
print(next(gen))
gen.close()