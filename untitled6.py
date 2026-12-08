from abc import ABC, abstractmethod
class shape(ABC):
    @abstractmethod()
    def area(self):
        pass
class circle(shape):
    def area(self):
        r=8
        print("circle area=",3.14*r*r)
class traingle(shape):
    def area(self):
        b=7
        h=7
        print("traingle area=",b*h*0.5)
