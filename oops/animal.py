#inheritance , multiple inheritance and multilevel inheritance
class Animal:
    def __init__(self,name:str):
        self.name = name
    def sleep(self):
        print(f"{self.name} is sleeping")

    def eat(self):
        print(f"{self.name} is eating")
    
class Prey(Animal):
    def flee(self):
        print(f"{self.name} is fleeing")
class Preadator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")

class Rabbit(Prey):
    pass

class Hawk(Preadator):
    pass

class Fish(Prey, Preadator):
    pass

rabbit = Rabbit("Bugs Bunny")
rabbit.eat()
rabbit.flee()