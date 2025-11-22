class abc:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def enter(self):
        self.a=input()
        self.b=input()
    def display(self):
        print(self.a)
        print(self.b)
k=abc(33,44)
f=abc(20,20)
k.display()
f.display()
f.enter()
f.display()

