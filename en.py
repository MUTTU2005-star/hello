class Addition:
 a = 10
 b = 20
def add(self):
    sum = self.a + self.b
    print(sum)

class Subtraction:
 x = 30
 y = 50
def sub(self):
    sub = self.x - self.y
    print(sub)

class multiplication(Addition,Subtraction):
 def mul(self):
    multi = self.a * self.b
    print(multi)

ob = Multiplication()
ob.dd()
ob.sub()
ob.mul()
