class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):  # Animal la inherit kela
    def bark(self):
        print("Dog barks: Woof Woof")

d = Dog()
d.sound()  # Parent chi method - Output: Animal makes sound
d.bark()   # Child chi method - Output: Dog barks: Woof Woof



class Animal:
    def sound(self):
        print("Animalmakes sound.")

class Dog(Animal):
    def bark(self):
        print("Dog barks: Woof Woof")

class Cat(Animal):
    def Meow(self):
        print("Cat Meows: Meow Meow")        

d = Dog()
d.sound()
d.bark()

c = Cat()
c.sound()
c.Meow()