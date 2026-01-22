class Student:
    #number of student class variable class variable 
    num = {}
    hm = {}
    #total marks of student 
    def __init__(self,name:str,standard: int, marks:int):
        self.name = name
        self.standard = standard
        self.marks = marks
        Student.num[standard] = Student.num.get(standard,0) + 1
        Student.hm[standard] = Student.hm.get(standard,0) + marks
    
    def info(self):
        return f"Name: {self.name} \nClass: {self.standard} \nmarks: {self.marks}"
    
    def class_avg(self):
        return Student.hm[self.standard] // Student.num[self.standard]