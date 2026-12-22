def my_decor(func):
    def wrapper():
        print("kaam is about to start")
        func()
        print("kaam ended")
    return wrapper

@my_decor
def say_hello():
    print("hello bro")

say_hello()