from dice import dice1
class Player:
    def __init__(self,name,Location,money,Players_assets):
        self.name = name
        self.Location = Location
        self.money = money
        self.Players_assets = [] 
        
    def payment(self,payment):
        self.money += payment
    def Getting_a_budget(self,sum):
        self.money -= sum
    def Player_movement(self):
        self.Location += dice1.num
    # def Purchase_decision(self):
    #     if 



class ComputerPlayer(Player):
    def __init__(self,Location,money):
        super().__init__(Location,money)



    def game_logic(self):
        if self.money > 200:
            return True


    
        
      
        
