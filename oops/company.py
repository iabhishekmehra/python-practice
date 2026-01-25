class Company:
    class Employee:
        def __init__(self,name:str, position:str):
            self.name = name
            self.position = position

    def __init__(self,name:str):
        self.name = name
        self.positions = []
        self.employees = []
    
    def add_employee(self,name,position):
        new_employee = self.Employee(name,position)
        self.employees.append(new_employee)
        self.positions.append(position)
    
    def employees_detail(self):
        return [f"{emp.name} is {emp.position} at {self.name}" for emp in self.employees]
    
    @staticmethod
    def is_valid_method(self,position:str):
        return position in self.positions
    
geora = Company("Geora")
geora.add_employee("Shachi", "Owner")
geora.add_employee("Abhishek", "Manager")


for emp in geora.employees_detail():
    print(emp)

print(geora.is_valid_method(geora,"Owner"))