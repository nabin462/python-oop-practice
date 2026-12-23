model=["DecisonTree","RandomForest","NeuralNetwork"]
accuracy=[85,95,90]
model_accuracy={name:score for name,score in zip(model,accuracy)}
print(model_accuracy)
#for condition
conditon={name:score for name,score in zip(model,accuracy)if score>=90}
print(conditon)