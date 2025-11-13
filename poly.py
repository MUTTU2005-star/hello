class Animal:
    def speak(self):
        print("The animal makes a sound.")

class Dog(Animal):
    def speak(self):
        print("The dog says Woof!")

class Cat(Animal):
    def speak(self):
        print("The cat says Meow!")

# Function that takes any Animal and calls speak
def make_animal_speak(animal):
    animal.speak()

# Create instances
dog = Dog()
cat = Cat()

# Demonstrate polymorphism
make_animal_speak(dog)  # Output: The dog says Woof!
