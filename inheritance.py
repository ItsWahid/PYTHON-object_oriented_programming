
# Example 1
class Animal:
    def __init__(self,name):
        self.name = name
    def sound(self):
        return f"{self.name} makes a sound."

# super() সাধারণত parent class-এর method override করার পরে parent version call করতে ব্যবহার হয়।
class Dog(Animal):
    bark = "Woof! Woof!! Woof!!!"
    def sound(self):
        base = super().sound()
        return f" {base}, then {self.name} barks {self.bark} "

jack = Dog("Jack")
print(jack.sound())


# Example 2
class Walker:
    def walk(self):
        return 'I can walk on land'

class Swimmer:
    def swim(self):
        return 'I can swim in water'

# Amphibian inherits from both Walker and Swimmer
class Amphibian(Walker, Swimmer):
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"I'm {self.name} the frog. {self.walk()} and {self.swim()}."

frog = Amphibian('Freddy')
print(frog.introduce())
# Output: I'm Freddy the frog. I can walk on land and I can swim in water.
