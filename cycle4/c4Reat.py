class Rectangle:

    def __init__(self, length, width):

        self.__length = length
        self.__width = width

    def area(self):

        return self.__length * self.__width


    def __lt__(self, other):

        if isinstance(other, Rectangle):

            return self.area() < other.area()

        return NotImplemented



rect1 = Rectangle(4, 5)
rect2 = Rectangle(6, 7) 
if rect1 < rect2:
    print("Rectangle 1 has a smaller area than Rectangle 2.")
else:
    print("Rectangle 1 does not have a smaller area than Rectangle 2.")