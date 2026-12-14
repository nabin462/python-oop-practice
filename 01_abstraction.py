from abc import ABC, abstractmethod
class AIModel(ABC):
 @abstractmethod
 def train(self):
  pass

 def show_info(self):
  print("AI model taining started")

class NeuralNetwork(AIModel):
 def train(self):
  print("AI training completed")

n=NeuralNetwork()
n.train()
n.show_info()
