


def hello_decorator(func):
    def wrapper(*args):
        print("Hello from decorator!!")
        return func(*args)
    return wrapper
    

@hello_decorator
def say_hello(*name):
    return "Hello " + ", ".join(name)

print(say_hello("javed Hassan", "james bond", "BeingHuman!"))