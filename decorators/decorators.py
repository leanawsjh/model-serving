


def print_greet(func):
    """I want to write a decorator that prints the values of two variables"""
    def wrapper(*args):
        print("postional arguments: ", args)
        return func(*args)
    return wrapper

@print_greet
def add_two(*numbers):
    """The funciton adds two variables"""
    return sum(numbers)

print(add_two(4, 5, 6))
