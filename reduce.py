from functools import reduce

scores=[50,69,58,47,23]
total=reduce(lambda x,y: x+y,scores)
print(total)
