class AIModel:
    def __init__(self, name):
        self.name = name
class NeuralNetwork(AIModel):
    def __init__(self, name, layers):
        super().__init__(name)
        self.layers = layers
model = NeuralNetwork("Image Classifier", 3)
print(model.name)
print(model.layers)