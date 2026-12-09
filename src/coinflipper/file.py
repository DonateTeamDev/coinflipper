import random
from . import config
class Flip:
    def __init__(self, name="Noname coin"):
        self.name=name
        self.heads=0
        self.tails=0

    def flip(self):
        a=random.randint(1, 2)
        if a==1:
            self.heads+=1
            if config.CURRENT_LANG=="ru":
                return "Орёл"
            else:
                return "Heads"
        elif a==2:
            self.tails+=1
            if config.CURRENT_LANG=="ru":
                return "Решка"
            else:
                return "Tails"
    def stats(self):
        if config.CURRENT_LANG=="ru":
            return f"Орлов: {self.heads}, решек: {self.tails}"
        else:
            return f"Heads: {self.heads}, tails: {self.tails}"
coin=Flip()