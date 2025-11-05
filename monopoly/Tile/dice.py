import random
class Dice:
    def __init__(self):
        self.num = random.randint(1,6)
    

   
dice1 = Dice()
print(dice1.num)

