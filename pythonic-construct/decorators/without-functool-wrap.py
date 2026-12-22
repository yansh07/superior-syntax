def my_decorator(fn):
    def wrapper(*args, **kwargs):
        print("Before")
        return fn(*args, **kwargs)
    return wrapper

@my_decorator
def add(a, b):
    """Add two numbers."""
    return a+b

print(add.__name__)
print(add.__doc__)

# functools.wraps(fn) zaroori hai kyunki jab tum wrapper function return karte ho, 
# toh Python fn ka identity/metadata (__name__, __doc__, __annotations__) khud se copy nahi karta—wo wrapper ka ban jaata hai.

# Isse real life mein kya toot-ta hai:

# Logs & debugging: Stack trace mein add ke bajay wrapper dikhega.
# Docs / Sphinx / FastAPI / tools: Auto-docs ya schema generators galat naam/docstring padhenge.
# Testing / introspection: inspect.signature ya unittest.mock confuse ho sakte hain.