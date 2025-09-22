class Shape:
    def area():
        return "area of the figure"
class Rectangle:
    def __init__(self,height,width):
        self.height=height
        self.width=width
    def area(self):
        return self.height*self.width
class Cirle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius*self.radius
def print_area(obj):
    print(obj.area())
r=Rectangle(5,6)
c=Cirle(7)
print_area(r)
print_area(c)