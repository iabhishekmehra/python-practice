class Car:
    num_car = 0
    def __init__(self, model:str, year:int, color:str, for_sale:bool):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale
        Car.num_car += 1
    def describe(self):
        print(f"{self.year} {self.color} {self.model}")
    
    