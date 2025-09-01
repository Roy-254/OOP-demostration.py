#1.Class design
class Superhero:
    """Base Superhero class with encapsulation"""
    
    def __init__(self, name, power, strength=50):
        self.name = name              # Public
        self._power = power           # Protected 
        self.__strength = strength    # Private 
    
    def introduce(self):
        return f"I am {self.name} with {self._power} power!"
    
    def get_strength(self):
        return self.__strength  # Controlled access to private data
    
    def use_power(self):
        return f"{self.name} uses {self._power}!"


class FlyingHero(Superhero):
    """Inheritance example"""
    
    def __init__(self, name, power, strength=50, altitude=1000):
        super().__init__(name, power, strength)  #  inheritance
        self.altitude = altitude
    
    def fly(self):
        return f"{self.name} flies at {self.altitude} feet!"

# OUTPUT

# ASSIGNMENT 1: CLASS DESIGN
# ------------------------------
# I am Superman with Flight power!
# Superman uses Flight!
# Strength: 90
# I am Batman with Gadgets power!
# Batman flies at 500 feet!


#2. POLYMORPHISM

class Animal:
    """Base class for polymorphism demo"""
    
    def __init__(self, name):
        self.name = name
    
    def move(self):
        return f"{self.name} moves"


class Dog(Animal):
    def move(self):
        return f"{self.name} runs on four legs!"


class Bird(Animal):
    def move(self):
        return f"{self.name} flies in the sky!"


class Fish(Animal):
    def move(self):
        return f"{self.name} swims in water!"


class Snake(Animal):
    def move(self):
        return f"{self.name} slithers on the ground!"


if __name__ == "__main__":
    print("🦸 ASSIGNMENT 1: CLASS DESIGN")
    print("-" * 30)
    
    # Create objects with constructors
    superman = Superhero("Superman", "Flight", 90)
    batman = FlyingHero("Batman", "Gadgets", 70, 500)
    
    
    print(superman.introduce())
    print(superman.use_power())
    print(f"Strength: {superman.get_strength()}")  # Access private data
    
    print(batman.introduce())
    print(batman.fly())  # Inheritance - unique method
    
    print("\n🐾 ASSIGNMENT 2: POLYMORPHISM")
    print("-" * 30)
    
    # Create different animals
    animals = [
        Dog("Buddy"),
        Bird("Eagle"), 
        Fish("Nemo"),
        Snake("Python")
    ]
    
    # Polymorphism using a for loop
    for animal in animals:
        print(animal.move()) 

# OUTPUT
# ASSIGNMENT 2: POLYMORPHISM
# -----------------------------
# Buddy runs on four legs!
# Eagle flies in the sky!
# Nemo swims in water!
# Python slithers on the ground!
