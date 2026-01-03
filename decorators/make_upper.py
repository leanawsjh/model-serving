
def make_upper(func):
    def wrapper():
        result = func()
        return result.upper()
    return wrapper
    
@make_upper
def greet():
    return "hello world!!"


output= greet()
print(output)