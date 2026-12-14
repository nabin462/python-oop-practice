from abc import ABC,abstractmethod
class student(ABC):
    @abstractmethod
    def info(self):
        pass
    def show_name(self,name):
        self.name=name
        print("Name:",self.name)

class roll(student):
    def info(self,roll):
        self.roll=roll
        print("Rollnumber:",self.roll)

r=roll()
r.show_name("nabin" )
r.info(25)
