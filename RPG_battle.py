import random

print("===== RPG Battle =====")

class Player:
    def __init__(self, name, rare_finds, potions, abilities, max_HP = 100, inventory = [], XP = 0, level = 1, HP = 100, finds = 0, points = 0, heal1 = 0, ability1 = 0, ability2 = 0, ability3 = 0, potion1 = 0, potion3 = 0):
        self.name = name
        self.HP = HP
        self.max_HP = max_HP
        self.inventory = inventory
        self.potions = potions
        self.XP = XP
        self.level = level
        self.abilities = abilities
        self.rare_finds = rare_finds
        self.points = points
        self.heal1 = heal1
        self.ability1 = ability1
        self.ability2 = ability2
        self.ability3 = ability3
        self.potion1 = potion1
        self.potion3 = potion3

    @classmethod
    def get_player(cls):
        name = input("Name: ")
        input(f"Hello, {name}, are you ready to battle your way to save the princess? ")
        print("You will begin from level 1(HP = 100, XP = 0).")

        rare_finds = []
        potions = []
        abilities = []
        return cls(name, rare_finds, potions, abilities)


    def setup_abilities(self):
        self.abilities = [
            {
                "ability": "Standard Attack",
                "points": "points: 0",
                "efficiency": "efficiency: 10",
                "damage": "damage: 20",
                "unlock level": "level: 1"
            },
            {
                "ability": "Heavy Attack",
                "points": "points: 1",
                "efficiency": "efficiency: 40",
                "damage": "damage: 40",
                "unlock level": "level: 2"
            },
            {
                "ability": "Fireball",
                "points": "points: 2",
                "efficiency": "efficiency: 60",
                "damage": "damage: 65",
                "unlock level": "level: 4"

            },
            {
                "ability": "Finisher",
                "points": "points: 3",
                "efficiency": "efficiency: 100",
                "damage": "instant kill",
                "unlock level": "level: 6"
            }
        ]

        for i, ability in enumerate(self.abilities, start = 1):
            print(f"{i}. {ability['ability']} - {ability['points']} - {ability['efficiency']} - {ability['damage']} - {ability['unlock level']}")


    def setup_potions(self):
        self.potions = [
            {
                "potion": "Damage Potion",
                "damage": "damage: 40",
                "points": "points: 1",
                "unlock_level": "level: 2"
            },
            {
                "potion": "Heal Potion",
                "damage": "heal: 40",
                "points": "points: 2",
                "unlock_level": "level: 3"
            },
            {
                "potion": "Poison",
                "damage": "damage: 50 + enemy damage - 10",
                "points": "points: 2",
                "unlock_level": "level: 5"
            },
            {
                "potion": "Fly",
                "damage": "fly above enemies",
                "points": "points: 3",
                "unlock_level": "level: 6"
            }
        ]

        for i, potion in enumerate(self.potions, start = 1):
            print(f"{i}. {potion['potion']} - {potion['damage']} - {potion['points']} - {potion['unlock_level']}")


    def level_up(self):
        if self.XP >= 200:

            if self.level < 6:
                self.level += 1
                self.max_HP += 10
                
                print(f"Your level is now: {self.level}.")
                print(f"Your max HP will be: {self.max_HP}") 

                if self.level == 2:
                    print("You have unlocked a new ability: 'Heavy Attack'.")
                    print("You have unlocked a new potion: 'Damage Potion'.")

                elif self.level == 3:
                    print("You have unlocked a new potion: 'Heal Potion'.")

                elif self.level == 4:
                    print("You have unlocked a new ability: 'Fireball'.")

                elif self.level == 5:
                    print("You have unlocked a new potion: 'Poison'.")

                elif self.level == 6:
                    print("You have unlocked a new ability: 'Finisher'.")
                    print("You have unlocked a new potion: 'Fly'.")
                    print("You have reached the max level!")

                self.XP -= 200

        else:
            print("You don't have enough XP yet.")


    def heal(self):
        if self.level < 3:
            print("You didn't unlock the heal potion yet.(level 3)")

        elif self.points < 3:
            print("You don't have enough points!")
        
        else:
            if self.HP == self.max_HP:
                print("You already have max health!")

            else:
                remining_health = self.max_HP - self.HP
                self.HP = self.max_HP
                self.heal1 += remining_health

                self.points -= 3
                print(f"Your HP is now {self.HP}")


    def attack(self, enemy):

        while True:
        
            print("Choose option:")
            print("1. Abilities")
            print("2. Potions")
            print("3. Back")

            number_2 = int(input("number: "))

            if number_2 == 1:
                print("Choose ability:")
                self.setup_abilities()
                print("5. Back")

                while True:

                    number_3 = int(input("number: "))

                    if number_3 == 1:
                        if enemy.HP - 20 < 0:
                            enemy.HP = 0
                            print(f"Enemy HP is now: {enemy.HP}")

                        else:
                            enemy.HP -= 20
                            print(f"Enemy HP is now: {enemy.HP}")

                        self.ability1 += 1
                        self.XP += 50
                        self.points += 1
                        return "attack"

                    
                    elif number_3 == 2:
                        if self.level < 2:
                            print("You didn't unlock that ability yet.")
                            print("Try again!")

                        elif self.points < 1:
                            print("You don't have enough points!")

                        elif enemy.HP - 40 < 0:
                            enemy.HP = 0
                            print(f"Enemy HP is now: {enemy.HP}")

                            self.ability2 += 1
                            self.XP += 100
                            self.points -= 1
                            return "attack"

                        else:
                            enemy.HP -= 40
                            print(f"Enemy HP is now: {enemy.HP}")

                            self.ability2 += 1
                            self.XP += 100
                            self.points -= 1
                            return "attack"


                    elif number_3 == 3:
                        if self.level < 4:
                            print("You didn't unlock that ability yet.")
                            print("Try again!")

                        elif self.points < 2:
                            print("You don't have enough points!")

                        elif enemy.HP - 65 < 0:
                            enemy.HP = 0
                            print(f"Enemy HP is now: {enemy.HP}")

                            self.ability3 += 1
                            self.XP += 130
                            self.points -= 2
                            return "attack"

                        else:
                            enemy.HP -= 65
                            print(f"Enemy HP is now: {enemy.HP}")

                            self.ability3 += 1
                            self.XP += 130
                            self.points -= 2
                            return "attack"


                    elif number_3 == 4:
                        if self.level < 6:
                            print("You didn't unlock that ability yet.")
                            print("Try again!")

                        elif self.points < 3:
                            print("You don't have enough points!")

                        else:
                            enemy.HP = 0
                            self.XP += 300
                            self.points -= 3
                            return "attack"


                    elif number_3 == 5:
                        break


            if number_2 == 2:

                if self.level < 1:
                    print("You didn't unlock the potions yet.")

                else:
                    print("Choose option:")
                    self.setup_potions()
                    print("5. Back")

                    while True:

                        number_4 = int(input("number: "))

                        if number_4 == 1:
                            if self.points < 1:
                                print("You don't have enough points!")

                            elif enemy.HP - 40 < 0:
                                enemy.HP = 0
                                print(f"Enemy HP is now: {enemy.HP}.")

                                self.XP += 100
                                self.potion1 += 1
                                self.points -= 1
                                return "attack"
                            
                            else:
                                enemy.HP -= 40
                                print(f"Enemy HP is now: {enemy.HP}.")

                                self.XP += 100
                                self.potion1 += 1
                                self.points -= 1
                                return "attack"


                        elif number_4 == 2:
                            print("You can't use that potion!")
                            break


                        elif number_4 == 3:
                            if self.level < 5:
                                print("You didn't unlock that potion yet.")
                                print("Try again!")

                            elif self.points < 2:
                                print("You don't have enough points!")

                            elif enemy.HP - 50 < 0:
                                enemy.HP = 0
                                print(f"Enemy HP is now: {enemy.HP}.")

                                self.XP += 150
                                self.potion3 += 1
                                self.points -= 2
                                return "attack"

                            else:
                                enemy.HP -= 50
                                print(f"Enemy HP is now: {enemy.HP}.")

                                self.XP += 150
                                enemy.damage -= 10
                                self.potion3 += 1
                                self.points -= 2
                                return "attack"


                        elif number_4 == 4:
                            if self.level < 6:
                                print("You didn't unlock that potion yet.")
                                print("Try again!")

                            elif self.points < 3:
                                print("You don't have enough points!")

                            else:
                                self.XP += 250
                                enemy.HP = 0
                                self.points -= 3
                                return "attack"

                        elif number_4 == 5:
                            break


            if number_2 == 3:
                break


    def is_alive(self):
        return self.HP > 0


    def see_stats(self):
        total_heal = self.heal1 
        total_damage = self.ability1 * 20 + self.ability2 * 40 + self.ability3 * 65 + self.potion1 * 40 + self.potion3 * 50
        print(f"Total Heal: {total_heal}")
        print(f"Total Damage: {total_damage}")


    def choose_action(self, enemy):
        while True:

            print(f"Choose an option:                   level: {self.level}  XP: {self.XP}")
            print(f"1. Attack                           health: {self.HP}  points: {self.points} (points increase with every standard attack)")
            print("2. Heal")
            print("3. Abilities")
            print("4. Potions")
            print("5. Level up")
            print("6. Stats")
            print("7. Exit")

            number_1 = int(input("number: "))

            if number_1 == 1:
                return self.attack(enemy)

            elif number_1 == 2:
                self.heal()
                    
            elif number_1 == 3:
                self.setup_abilities()

            elif number_1 == 4:
                self.setup_potions()

            elif number_1 == 5:
                self.level_up()

            elif number_1 == 6:
                self.see_stats()
            
            elif number_1 == 7:
                choice = input("Are you sure you want to leave the game? Your progress will not be saved.(answer with 'yes' or 'no') ")
                if choice.lower() == 'yes':
                    print("Goodbye!")
                    return "Exit"





class Enemy:
    def __init__(self, name, HP, damage):
        self.name = name
        self.HP = HP
        self.damage = damage

    @classmethod
    def choose_enemy(cls):
        enemy = random.choice(enemies)
        print(f"You've ecountered a {enemy.name} - 'HP': {enemy.HP} - 'damage': {enemy.damage}!")
        return cls(enemy.name, enemy.HP, enemy.damage)

    def attack(self, player):
        if player.HP - self.damage < 0:
            player.HP = 0
            print(f"The enemy attacked you! Your HP is now: {player.HP}")

        else:
            player.HP -= self.damage
            print(f"The enemy attacked you! Your HP is now: {player.HP}")

    def is_alive(self):
        return self.HP > 0


enemy1 = Enemy("Goblin", 50, 10)
enemy2 = Enemy("Zombie", 60, 15)
enemy3 = Enemy("Skeleton", 55, 15)
boss1 = Enemy("Giant", 120, 20)
boss2 = Enemy("Mega Knight", 150, 30)
ultimate_boss = Enemy("Godzilla", 250, 40)

enemies = [enemy1, enemy2, enemy3]


enemy_kills = 0

def main():
    global enemy_kills

    player = Player.get_player()
    enemy = Enemy.choose_enemy()

    while True:

        action = player.choose_action(enemy)

        if action == "attack":
            
            if not enemy.is_alive():
                print(f"{enemy.name} has been defeated!")
                enemy_kills += 1

                if enemy_kills < 5:
                    enemy = Enemy.choose_enemy()

                elif enemy_kills == 5:
                    enemy = boss1
                    print("The Giant has appeared!")

                elif enemy_kills == 6:
                    enemy = boss2
                    print("The Mega Knight has appeared!")

                elif enemy_kills == 7:
                    enemy = ultimate_boss
                    print("Godzilla has appeared!")

                elif enemy_kills == 8:
                    print("YOU SUCCESSFULLY SAVED THE PRINCESS!")
                    print(f"Kill count: {enemy_kills}")
                    print("YOU HAVE WON THE GAME!")
                    break
            
            else:
                enemy.attack(player)

                if not player.is_alive():
                    print("You have been defeated!")
                    print("Game Over!")
                    break

        if action == "Exit":
            break


if __name__ == "__main__":
    main()
