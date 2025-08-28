class Person:
    def __init__(self, name):
        self.name = name
        print(f"{self.name} created.")

    def __del__(self): #destructor
        print(f"{self.name} is being destroyed!")

# Creating and deleting an object
p1 = Person("Bob")
del p1  # Destructor is called 
print(p1.name)