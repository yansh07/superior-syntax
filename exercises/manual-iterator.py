class ChunkedLines:
    def __init__(self, lines: list, n: int):
        if n <= 0:
            raise ValueError("Batch size n must be greater than 0")
        self.lines = lines
        self.n = n
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        # If we've reached or passed the end of the list, stop iterating
        if self.index >= len(self.lines):
            raise StopIteration
        
        # Slice out the next batch of size n
        batch = self.lines[self.index : self.index + self.n]
        self.index += self.n
        return batch


sample_lines = ["line 1", "line 2", "line 3", "line 4", "line 5"]
chunker = ChunkedLines(sample_lines, n=2)

print(next(chunker))
print(next(chunker))
print(next(chunker))

try:
    next(chunker)
except StopIteration:
    print("Success: StopIteration was raised past the end!")