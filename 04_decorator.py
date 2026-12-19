import time 
from functools import wraps
def decorator(fun):
    @wraps(fun)
    def wrapper(*args,**kwargs):
        start=time.perf_counter()
        result=fun(*args,**kwargs)
        end=time.perf_counter()
        execution=end-start
        print("Exection time;",execution)
        return result
    return wrapper
@decorator
def star(model):
    print("model",model)

star("neural")