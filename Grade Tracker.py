class Student():
    def __init__(self, name:str, s_id :int):
        self.name = name
        self.s_id = s_id
        self.courses = {}
    
    def add_course(self,subj,grade):
        self.courses[subj] = grade
    
    def get_grades(self):
        print(f"{self.name}'s grades : ")
        for subj, grade in self.courses.items():
            print(f"{subj} : {grade}")
    
    def calculate_average(self):
        if not self.courses:
            return 0
        else:
            total = sum(self.courses.values())
            return total/len(self.courses)


alice = Student("Alice", 1)
alice.add_course("Math", 90)
alice.add_course("Science", 95)
alice.get_grades()
print("Average:", alice.calculate_average())

print()

bob = Student("Bob", 2)
bob.add_course("Math", 70)
bob.add_course("Science", 65)
bob.get_grades()
print("Average:", bob.calculate_average())