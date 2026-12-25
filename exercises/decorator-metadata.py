import inspect
import time

#without wrap
def retry_timer_no_wraps(fn):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        for attempt in range(1, 4):
            try:
                result = fn(*args, **kwargs)
                elapsed = time.perf_counter() - start
                print(f"[Success] Attempt {attempt} took {elapsed:.4f}s")
                return result
            except Exception as e:
                print(f"[Retry {attempt}] Failed: {e}")
        raise RuntimeError("All attempt failed")

    return wrapper

@retry_timer_no_wraps
def fetch_user_bad(user_id: int, include_history: bool = False):
    """Fetch user profile."""
    return {"id": user_id, "history": include_history}

print("=== WITHOUT @wraps ===")
print("Name     :", fetch_user_bad.__name__)
print("Signature:", inspect.signature(fetch_user_bad))

from functools import wraps
#with wrap
def retry_timer_with_wraps(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        for attempt in range(1, 4):
            try:
                result = fn(*args, **kwargs)
                elapsed = time.perf_counter() - start
                print(f"[Success] Attempt {attempt} took {elapsed:.4f}s")
                return result
            except Exception as e:
                print(f"[Retry {attempt}] Failed: {e}")
        raise RuntimeError("All attempt failed")

    return wrapper

@retry_timer_with_wraps
def fetch_user_good(user_id: int, include_history: bool = False):
    """Fetch user profile."""
    return {"id": user_id, "history": include_history}

print("\n=== WITH @wraps ===")
print("Name     :", fetch_user_good.__name__)
print("Signature:", inspect.signature(fetch_user_good))