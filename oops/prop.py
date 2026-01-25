class Rectangle:
    def __init__(self,length,breadth,unit):
        self._length = length
        self._breadth = breadth
        self.unit = unit

    @property
    def breadth(self):
        return f"{self._breadth:.1f}{self.unit}"
    
    @property
    def length(self):
        return f"{self._length:.1f}{self.unit}"
    
    def __str__(self):
        return f"Rectange with length of {self.length} and breadth of {self.breadth}"
    
    @breadth.setter
    def breadth(self,new_breadth:int):
        if new_breadth > 0:
            self._breadth = new_breadth
        else:
            print(f"Provide a valid value for breadth")
    
    @length.setter
    def length(self,new_length):
        if new_length > 0:
            self._length = new_length
        else:
            print(f"Please provide a valid value for length")
    
    @length.deleter
    def length(self):
        del self._length
        print("Length Deleted succesfully")

    @breadth.deleter
    def breadth(self):
        del self._breadth
        print("Breadth Deleted succesfully")
    
rectangle = Rectangle(5,5,"cm")

del rectangle.length

rectangle.length = 14

print(rectangle)