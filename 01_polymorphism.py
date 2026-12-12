class student():
    def show(self):
        print("student")

class roll(student):
    def show(self,roll):
        self.roll=roll
        print("Roll:",roll)

r=roll()
r.show(20)