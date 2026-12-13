class employee():
    def __init__(self,name):
         self.__name=name

    def showemp(self):
         return self.__name

class salary(employee):
     def __init__(self, name,salary):
          super().__init__(name)
          self.__salary=salary

     def show(self):
          print("Name:",self.showemp())
          print("Salary:",self.__salary)
s=salary("nabin",50000)
s.show()