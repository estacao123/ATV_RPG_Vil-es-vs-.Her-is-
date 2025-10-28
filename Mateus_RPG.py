from abc import ABC, abstractmethod
import random
import time

# ============================
# CLASSES BASE
# ============================
class Player(ABC):
    def __init__(self, name, HP, SP, DEF, level):
        self.name = name
        self.HP = HP
        self.SP = SP
        self.DEF = DEF
        self.level = level

    @abstractmethod
    def stack(self):
        pass

    def damage(self):
        return 100

    def __str__(self):
        return f"Name: {self.name}, HP: {self.HP}, Mana: {self.SP}, Defesa: {self.DEF}, Level: {self.level}, Dano: {self.damage()}"


class Villan(ABC):
    def __init__(self, name, HP, SP, DEF, level):
        self.name = name
        self.HP = HP
        self.SP = SP
        self.DEF = DEF
        self.level = level

    @abstractmethod
    def stack(self):
        pass

    def damage(self):
        return 100

    def __str__(self):
        return f"Name: {self.name}, HP: {self.HP}, Mana: {self.SP}, Defesa: {self.DEF}, Level: {self.level}, Dano: {self.damage()}"


# ============================
# HERÓIS
# ============================
class Wizard(Player):
    def __init__(self, name, HP, SP, DEF, level, power):
        super().__init__(name, HP, SP, DEF, level)
        self.power = power

    def stack(self):
        return "Inglaterra"

    def damage(self):
        return self.power * 10 + super().damage()


class Warrior(Player):
    def __init__(self, name, HP, SP, DEF, level, strength):
        super().__init__(name, HP, SP, DEF, level)
        self.strength = strength

    def stack(self):
        return "Britânia"

    def damage(self):
        return self.strength * 20 + super().damage()


class Archer(Player):
    def __init__(self, name, HP, SP, DEF, level, arrow):
        super().__init__(name, HP, SP, DEF, level)
        self.arrow = arrow

    def stack(self):
        return "Mongólia"

    def damage(self):
        return self.arrow * 15 + super().damage()


# ============================
# VILÕES
# ============================
class BlackWizard(Villan):
    def __init__(self, name, HP, SP, DEF, level, power):
        super().__init__(name, HP, SP, DEF, level)
        self.power = power

    def stack(self):
        return "Inferno"

    def damage(self):
        return self.power * 10 + super().damage()


class Goblin(Villan):
    def __init__(self, name, HP, SP, DEF, level, strength):
        super().__init__(name, HP, SP, DEF, level)
        self.strength = strength

    def stack(self):
        return "Pântano Sombrio"

    def damage(self):
        return self.strength * 20 + super().damage()


class DarkArcher(Villan):
    def __init__(self, name, HP, SP, DEF, level, arrow):
        super().__init__(name, HP, SP, DEF, level)
        self.arrow = arrow

    def stack(self):
        return "Mongólia Negra"

    def damage(self):
        return self.arrow * 15 + super().damage()


# ============================
# INSTÂNCIAS
# ============================
playerList = [
    Warrior("Guerreiro", 600, 10, 80, 15, 5),
    Archer("Arqueiro", 570, 10, 70, 80, 6),
    Wizard("Mago", 420, 1000, 50, 50, 4)
]

VillanList = [
    Goblin("Goblin", 600, 10, 80, 15, 5),
    DarkArcher("Arqueiro das Trevas", 570, 10, 70, 80, 6),
    BlackWizard("Feiticeiro", 420, 1000, 50, 10, 4)
]

print("===== 🛡️ Heróis =====")
for p in playerList:
    print(p)

print("\n===== ☠️ Vilões =====")
for v in VillanList:
    print(v)
print("--------------------------------------------------------\n")


# ============================
# BATALHA
# ============================
def battle():
    round_count = 1
    while playerList and VillanList:
        print(f"\n⚔️  ROUND {round_count} ⚔️")
        round_count += 1

        number = random.randint(1, 2)
        P1 = random.choice(playerList)
        P2 = random.choice(VillanList)

        if number == 1:
            # Heróis atacam
            print(f"{P1.name} ataca {P2.name}!")
            time.sleep(0.5)

            dano = max(P1.damage() - P2.DEF, 0)
            P2.HP -= dano
            print(f"{P1.name} causou {dano} de dano! HP de {P2.name}: {P2.HP}")
            time.sleep(0.5)

            if P2.HP <= 0:
                print(f"{P2.name} foi derrotado!")
                VillanList.remove(P2)
                time.sleep(0.5)

        else:
            # Vilões atacam
            print(f"{P2.name} ataca {P1.name}!")
            time.sleep(0.5)

            dano = max(P2.damage() - P1.DEF, 0)
            P1.HP -= dano
            print(f"{P2.name} causou {dano} de dano! HP de {P1.name}: {P1.HP}")
            time.sleep(0.5)

            if P1.HP <= 0:
                print(f"{P1.name} foi derrotado!")
                playerList.remove(P1)
                time.sleep(0.5)

        if not playerList:
            print("\n☠️  Os vilões venceram a batalha!")
            break
        elif not VillanList:
            print("\n🏆  Os heróis venceram a batalha!")
            break
        else:
            print("\n🔁 Próximo Round...\n")
            time.sleep(0.5)


# ============================
# INÍCIO
# ============================
battle()
 
