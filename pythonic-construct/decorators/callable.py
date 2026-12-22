from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

def logged(fn: Callable[P, R]) -> Callable[P, R]:
    @wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"Calling {fn.__name__}")
        return fn(*args, **kwargs)
    return wrapper

# Python runtime par Callable enforce nahi karta, par type checkers (mypy, pyright) 
# aur IDE autocomplete ko batata hai ki fn ek callable function hai:

# Simple case mein Callable[..., Any] likh dete hain, par ParamSpec + TypeVar se add(a, b) 
# ke exact arguments aur return type bhi safe rehte hain.

# Flow: with (context manager) se kaise alag hai?
# Decorator (@): Definition time par chalta hai—add = my_decorator(add). Function ki behavior permanently wrap ho jaati hai.
# Context manager (with): Execution time par chalta hai—block ke andar jaane aur nikalne par setup/cleanup karta hai.