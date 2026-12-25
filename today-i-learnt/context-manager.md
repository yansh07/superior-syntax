```python

def __enter__(self):
        self.start_time = time.perf_counter()
        return self

```


1. What __enter__ Does

When Python hits the line with Timer("Normal Task") as t:, it immediately runs __enter__(self).
• Its job: Prepare the resource. Here, it records the exact start timestamp (self.start_time = time.perf_counter()).
• The return self part: Whatever __enter__ returns gets assigned to the variable after as (in this case, t). Returning self lets you access t.elapsed or t.label inside or after the block. If you don't need a variable (with Timer():), Python simply ignores the return value.


```python
def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = time.perf_counter()
        self.elapsed = end_time - self.start_time
        status = f"failed with {exc_type.__name__}" if exc_type else "completed"
        print(f"[{self.label}] {status} in {self.elapsed:.4f}s")
        return False

```


2. What __exit__ Does

As soon as the indented code inside the with block finishes—whether it completes normally, hits a return statement, or raises an error—Python always calls __exit__.
• Its job: Tear down or finalize the resource. Here, it calculates the elapsed time and prints the summary.

```python
print("--- Testing ValueError Exception ---")
try:
    with Timer("Failing Task"):
        time.sleep(0.10)
        raise ValueError("Invalid input provided")
except ValueError as e:
    print(f"Caught expected error outside context: {e}")

```


3. Why exc_type, exc_val, and exc_tb Exist

You do not pass these arguments yourself; Python passes them automatically when calling __exit__. They solve a critical problem: how to clean up safely and decide what to do when an error happens inside the with block.

exc_type ->	The class of the exception	-> None	-> <class 'ValueError'>  
exc_val ->	The actual error object/message ->	None ->	ValueError('Invalid input provided')  
exc_tb	-> The traceback object (call stack) ->	None ->	<traceback object at 0x...>  


What problem do they solve?
1. Inspection: They let __exit__ know why the block ended. In our Timer, checking if exc_type: tells us whether to print "completed" or "failed with ValueError".
2. Error Suppression (Control): By inspecting these values, __exit__ can decide whether to let the crash continue or swallow it:
	• return False (or None): Tells Python, "I finished cleaning up, now let the error crash/propagate normally."
	• return True: Tells Python, "I handled this error—suppress it and continue running the program as if nothing happened."


4. What Happens If You Don't Define Those Parameters?

If you write def __exit__(self): without those three parameters, Python will immediately crash with a TypeError the moment the with block ends.
Because the with statement protocol is hardcoded in Python to call obj.__exit__(type, value, traceback), leaving them out causes a mismatch:

*TypeError: Timer.__exit__() takes 1 positional argument but 4 were given*

(Note: If you don't care about inspecting the error inside __exit__, you can write def __exit__(self, *args): to accept and ignore all three arguments cleanly.)