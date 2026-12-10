class AIModel():
    def show_name(self):
        print("General AI nodel")

class NeuralNetwork(AIModel):
    def train(self):
        print("Training a neural network")

n=NeuralNetwork()
n.train()
n.show_name()