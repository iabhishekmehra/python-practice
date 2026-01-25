class Student:
    count = 0
    avg_marks = 0
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        Student.count += 1
        Student.avg_marks += marks
    
    @staticmethod
    def is_valid_standard(std:int):
        standards = [1,2,3,4,5,6,7,8,9,10,11,12]
        return std in standards
    
    @classmethod
    def avg_mark(cls):
        return 0 if Student.avg_marks == 0 else (Student.avg_marks / Student.count)
    

student1 = Student("Shachi",99)
student2 = Student("Abhishek",92)

print(Student.avg_mark())