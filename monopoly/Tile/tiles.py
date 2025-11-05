from abc import ABC, abstractmethod
# from monopoly.Tile.player import Player, ComputerPlayer
class Player:
    def __init__(self,name,location,money):
        self.name = name
        self.Location = location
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
    def __init__(self,name,location, money):
        super().__init__(name,location, money)



    def game_logic(self):
        if self.money > 200:
            return True


class Tile(ABC):
    def __init__(self,name,type):
        self.name = name
        self.type = type
        self.must_pay = False
    

    @abstractmethod
    def action(self):
        pass

class PropertyTile(Tile):
    def __init__(self,name,type,city,price,rent):
        super().__init__(name,type)
        self.ownership = None
        self.city = city
        self.price = price
        self.rent = rent

    def action(self, potensial_owner):
        if self.ownership is None:
            print("fgf")
            if isinstance(potensial_owner, ComputerPlayer):
                print("hhh")
                if potensial_owner.game_logic():
                    print("hh")
                    self.ownership = potensial_owner
                    self.must_pay = True
            elif isinstance(potensial_owner, Player):
                can_bay = input("this property is available - would you like to by? (y/n)")
                if can_bay == "y":
                    self.ownership = potensial_owner
                    self.must_pay = True
                 
        else:
            potensial_owner.money -= self.rent
            self.ownership.money += self.rent

    

class RailTile(Tile):
    def __init__(self,name,type,ownership):
        super().__init__(name,type)
        self.ownership = ownership


class BonusTile(Tile):
    def __init__(self):
        super().__init__()


class TaxTile(Tile):
    def __init__(self):
        super().__init__()

class JailTile(Tile):
    def __init__(self):
        super().__init__()

class GoToJailTile(Tile):
    def __init__(self):
        super().__init__()


if __name__ == "__main__":

    Playe1 = Player("david",5,0)
    tile1 = PropertyTile("אלנבי", "property", 400, 150, "תל אביב")
    computerPlayer1 = ComputerPlayer(0, 0,300)
    print(tile1.action(computerPlayer1))
    print(tile1.must_pay)
    print(tile1.ownership)