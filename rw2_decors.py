from functools import wraps

def decor(func):
    # to keep the original func features unchanged
    @wraps(func)
    def wrapper():
        print("Before execution")
        func()
    return wrapper

@decor
def greet():
    """This function greets the user"""
    print("Hello Harshitha")

greet()
# gives name of the functiion without@wrap :wrapper
print(greet.__name__)
# gives inner statement without@wrap:none
print(greet.__doc__)