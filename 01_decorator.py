def my_decorator(learning):
    def wrapper():
        print("start")
        learning()
        print("End")
    return wrapper
@my_decorator
def learning():
    print("Learning python")

learning()