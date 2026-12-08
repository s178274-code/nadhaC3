class student:
    def getdata(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name entered ",self.name)
        print("age entered",self.age)
s=student()
n="nadha"
a=16
s.getdata(n,a)
s.display()