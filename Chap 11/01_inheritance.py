class Animal:
    def __init__(self,name):
        self.name = name

    def info(self):
        print(f"{self.name} is of {self.breed} breed.")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def sound(self):
        print(self.name,"barks.")
    
    def found_in(self,region):
        print(self.breed,f"is generally found in {region}." )

d = Dog("Buddy","German Shepherd")  
d.info()
d.sound()
d.found_in("Germany")