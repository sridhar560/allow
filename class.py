class car:

    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def display(self):
        return f"car brand is {self.brand} and model is {self.model}"


car1=car("BMW","X5")
print(car1.display())
car2=car("Audi","A6")
print(car2.display())

