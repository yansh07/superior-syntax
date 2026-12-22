import gc
import weakref

class Node:
    def __init__(self, name):
        self.name = name
        self.partner = None

gc.disable()

a = Node("Node A")
b = Node("Node B")
a.partner = b
b.partner = a

weak_a = weakref.ref(a)
weak_b = weakref.ref(b)

del a 
del b

print("Before gc.collect():", weak_a(), weak_b())

collected = gc.collect()

print(f"Objectes collected: {collected}")
print("After gc.collect():", weak_a(), weak_b())