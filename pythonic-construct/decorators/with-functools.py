from functools import wraps

def my_decorator(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print("Before")
        return fn(*args, **kwargs)
    return wrapper

@my_decorator
def add(a, b):
    """Add two numbers"""
    return a + b

print(add.__name__)
print(add.__doc__)

# @wraps(fn) andar se wrapper par original fn ka metadata copy kar deta hai 
# (saath hi __wrapped__ attribute bhi set karta hai, taaki zaroorat pade toh original function tak pahunch sako).