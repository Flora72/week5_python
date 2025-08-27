class Animal:
    def move(self):
        return "The animal moves."

class Bird(Animal):
    def move(self):
        return "Flying through the sky "

class Fish(Animal):
    def move(self):
        return "Swimming in the deep "

class Cat(Animal):
    def move(self):
        return "Leaping gracefully"

# Example on how to use polymorphism
creatures = [Bird(), Fish(), Cat()]

for creature in creatures:
    print(creature.move())
