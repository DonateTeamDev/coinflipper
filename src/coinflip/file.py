import random
class Flip:
    def __init__(self, name="Безымянная монетка"):
        self.name=name
        self.heads=0
        self.tails=0

    def flip(self):
        a=random.randint(1, 2)
        if a==1:
            self.heads+=1
            return "Орёл"
        elif a==2:
            self.tails+=1
            return "Решка"
    def stats(self):
        return f"Орлов: {self.heads}, решек: {self.tails}"
coin=Flip()