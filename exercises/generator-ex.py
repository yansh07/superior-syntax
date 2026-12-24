import tempfile
from pathlib import Path

def chunked_temp_lines(file_path: str | Path, n: int):
    if n <= 0:
        raise ValueError("Batch size must be greator than 0")

    source = Path(file_path)
    if not source.is_file():
        raise FileNotFoundError(f"No file found at: {source}")

    tmp = tempfile.NamedTemporaryFile(mode="w+", encoding="utf-8", delete=True)
    try:
        with source.open("r", encoding="utf-8") as src:
            tmp.write(src.read())
        tmp.flush()
        tmp.seek(0)

        batch = []
        for line in tmp:
            batch.append(line.rstrip("\n"))
            if len(batch) == n:
                yield batch
                batch = []
            if batch:
                yield batch
    except GeneratorExit:
        tmp.flush()
        raise
    finally:
        tmp.close()

gen = chunked_temp_lines("exercises/test.txt", n=5)
print(next(gen))
print(next(gen))
gen.close()