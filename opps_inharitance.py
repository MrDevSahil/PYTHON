class Wizard:
    def __init__(self, name):
        if not name:
            raise ValueError("Invalid name")
        self.name = name

class Professor(Wizard):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

class Student(Wizard):
    def __init__(self, name, house):
        super().__init__(name)
        self.house = house

def main():
    wizard = Wizard("Albus")
    professor = Professor("Severus", "Defence Against Dark Arts")
    student = Student("Harry", "Gryffindor")

if __name__ == "__main__":
    main()
