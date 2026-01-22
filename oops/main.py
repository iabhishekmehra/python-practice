from student import Student
from animal import Animal, Dog
student1 = Student("Abhishek",12, 94)
student2 = Student("Shachi", 12, 96)
student3 = Student("Aryan", 10, 90)
student4 = Student("Gouri", 9, 94)

print(student3.info())

print(student3.class_avg())

dog = Dog("Scooby")

dog.eat()
dog.walk()
dog.speak()