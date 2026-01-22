#super() method use

class Shape:
    def __init__(self,color:str, is_filled:bool):
        self.color = color
        self.is_filled = is_filled
    
    def describe(self):
        print(f"It is {self.color} and {"filled" if self.is_filled else "not filled"}.")
    
class Circle(Shape):
    def __init__(self,color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius = radius

    def describe(self):
        print(f"Area of circle is {3.14 * self.radius ** 2} centimeter square")
        super().describe()

circle = Circle("Red", True, 5)
circle.describe()