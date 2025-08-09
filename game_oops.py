class Player:
    def __init__(self,name,health,attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
    def display_info(self):
        print(f"{self.name}: Health = {self.health}, Attack = {self.attack_power}")
    def take_damage(self,damage):
        self.health -= damage
        print(f"{self.name} took {damage} damage. Health is now {self.health}.")


#
# player_one = Player("Titan",100,5)
# player_two = Player("Brian",100,7)
# player_one.display_info()
# player_one.take_damage(4)
# player_two.display_info()
# player_two.take_damage(12)
'''
# Titan: Health = 100, Attack = 5
# Titan took 4 damage. Health is now 96.
# Brian: Health = 100, Attack = 7
# Brian took 12 damage. Health is now 88.
'''
class Warrior(Player):
    def __init__(self,name,health,attack_power,armor_rating):
        super().__init__(name,health,attack_power)
        self.armor_rating = armor_rating
    def block_attack(self):
        print(f"{self.name} raises their shield and blocks the attack!")
    def display_status(self):
        print(f"{self.name}: Health = {self.health}, Attack = {self.attack_power},Armor = {self.armor_rating}")


class Wizard(Player):
    def __init__(self,name,health,attack_power,mana):
        super().__init__(name,health,attack_power)
        self.mana =  mana


    def cast_spell(self,spell_name):
        if self.mana >=10:
            self.mana -= 10
            print(f"{self.name} doesn't have enough mana!")
        else:
            print(f"{self.name} doesn't have enough mana!")
    def display_status(self):
        print(f"{self.name}: Health = {self.health}, Attack = {self.attack_power},mana = {self.mana}")

def battle_round(attacker,defender):
    print(f"\n --- Battle Round ---")
    print(f"{attacker.name} attacks {defender.name}!")
    defender.take_damage(attacker.attack_power)

# Create character objects
my_warrior = Warrior("Sky",100,12,5)
my_wizard = Wizard("White",80,20,50)

#Display their initial status
my_warrior.display_status()
my_wizard.display_status()

battle_round(my_warrior,my_wizard)
# wizard status after taking damage
my_wizard.display_status()

battle_round(my_wizard,my_warrior)
my_warrior.display_info()

'''

Sky: Health = 100, Attack = 12,Armor = 5
White: Health = 80, Attack = 20,mana = 50

 --- Battle Round ---
Sky attacks White!
White took 12 damage. Health is now 68.
White: Health = 68, Attack = 20,mana = 50

 --- Battle Round ---
White attacks Sky!
Sky took 20 damage. Health is now 80.
Sky: Health = 80, Attack = 12

''' 