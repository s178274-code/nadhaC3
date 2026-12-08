class rectangle:
    def getdata(self,l,b):
        self.l=l
        self.b=b
    def calc(self):
        self.a=self.l*self.b
    def display(self):
        print("area rectangle= ",self.a)
class traingle:
    def getdata(self,b,h):
        self.b=b
        self.h=h
    def calc(self):
        self.a=self.b*self.h/2
    def display(self):
        print("area traingle= ",self.a)
class circle:
    def getdata(self,r):
        self.r=r
    def calc(self):
        self.a=self.r*self.r *3.14
    def display(self):
        print("area of circle= ",self.a)
r=rectangle()
r.getdata(5,5)
r.calc()
r.display()
t=traingle()
t.getdata(8,8)
t.calc()
t.display()
c=circle()
c.getdata(5)
c.calc()
c.display()