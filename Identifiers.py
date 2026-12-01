x=100
y=1000
z_30=4000
print(id(x))
print(id(y))
print(id(z_30))

def addition():
    a=100
    b=200
    print("Sum of two numbers is:",a+b)
addition()

class Hello:
    def wish(self,name):
        print("Hello,",name)
h=Hello()
h.wish("Aish")