## 6. Dataclasses vs. Pydantic (Data rakhne ke dabbe)

Dono ka kaam hai structured data (jaise User ki details) ko clean classes mein rakhna, par dono mein ek bada farq hai: **Validation (Checking)**.

| Feature | Dataclasses (Built-in Python) | Pydantic (External Library - `pip install pydantic`) |
| :--- | :--- | :--- |
| **Main Kaam** | Boilerplate code (`__init__`, `__repr__`) bachana. | Data ko validate aur parse karna. |
| **Strict Checking?** | **Nahi.** Agar `age: int` mein `"abc"` daaloge toh accept kar lega. | **Haan!** `"abc"` daalne par turant `ValidationError` dega. |
| **Auto-Conversion** | **Nahi karta** (`"25"` string hi rahega). | **Kar deta hai** (`"25"` ko automatically `25` int bana dega). |
| **Kab Use Karein?** | Jab data aapke apne code ke andar ban raha ho aur bharosemand ho. | Jab data bahar se aa raha ho (API, JSON, User Form). |

### Short Code Examples

#### 1. Dataclasses (No Validation)
```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int

# Galat data (string in age) bhi accept kar lega bina error diye
u = User(name="Rahul", age="abc")
print(u)  # Output: User(name='Rahul', age='abc')
```

#### 2. Pydantic (Strict Validation & Auto-Conversion)
```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

# Auto-conversion: "25" ko int 25 bana dega
u1 = User(name="Rahul", age="25")
print(u1.age, type(u1.age))  # Output: 25 <class 'int'>

# Strict checking: "abc" par turant ValidationError dega
u2 = User(name="Rahul", age="abc")  # Raises ValidationError!
```
