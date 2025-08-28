# Base class: Person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        print(f"Hi, I'm {self.name}, and I'm {self.age} years old.")

# Subclass: Superhero inherits from Person
class Superhero(Person):
    def __init__(self, name, age, superpower, alias):
        super().__init__(name, age)
        self.superpower = superpower
        self.alias = alias
    
    def use_power(self):
        print(f"{self.alias} uses {self.superpower}!")

    def introduce(self):
        # Polymorphism: override introduce method
        print(f"I'm {self.alias}, also known as {self.name}, and I fight crime with my {self.superpower}.")

# Example usage
hero1 = Superhero("Clark Kent", 30, "Super Strength", "Superman")
hero1.introduce()
hero1.use_power()
