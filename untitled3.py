class rectangle:
    def getdata(self,l,b):
        self.l=l
        self.b=b
class Area(rectangle):
    def calc(self):
        self.a=self.l*self.b
    def display(self):
        print("Area= ",self.a)
A=Area()
A.getdata(5,5)
A.calc()
A.display()
