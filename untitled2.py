class rectangle:
    l=4
    b=8
class Area(rectangle):
    a=rectangle.l*rectangle.b
    def display(self):
        print("area= ",self.a)
A=Area()
A.display()