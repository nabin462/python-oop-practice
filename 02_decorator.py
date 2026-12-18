def AIModel(fun):
    def wrapper():
        print("Start training")
        fun()
        print("AI model training completed")
    return wrapper
@AIModel
def train():
    print("AI model training")
    
train()