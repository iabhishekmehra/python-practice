#composition 

class Engine:
    def __init__(self,horse_power):
        self.horse_power = horse_power


class Wheel:
    def __init__(self,wheel_size):
        self.wheel_size = wheel_size

#composited object it owns engine and wheel object
class Car:
    def __init__(self,model,horse_power,wheel_size):
        self.model = model
        self.engine = Engine(horse_power)
        self.wheels = [Wheel(wheel_size) for _ in range(4)]

    def describe(self):
        print(f"{self.model} with {self.engine.horse_power} HP engine and {self.wheels[0].wheel_size} inch wheels")
car = Car("Fortuner",540,18)
car.describe()

#if car object deleted then engine and wheel also will be deleted ; they cannot exist independently