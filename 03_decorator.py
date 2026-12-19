def decorator(fun):
    def wrapper(*args,**kwargs):
        print("Starting training")
        result=fun(*args,**kwargs)
        print("Traning finished")
        return result
    return wrapper
@decorator
def ai(model,epchos,learning_rate):
    print("model:",model)
    print("epchos:",epchos)
    print("learning rate:",learning_rate)

dat=ai("neural",50,learning_rate=0.1)
print(dat)