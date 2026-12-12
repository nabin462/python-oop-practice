class teacher():
    def show(self):
        print("showing..")

class salary(teacher):
    def show(self):
        self.salary=50000
        print("salary:",self.salary)

class faculty(teacher):
    def show(self):
        self.faculty="science"
        print("Faculty:",self.faculty)

s=salary()
f=faculty()
f.show()
s.show()