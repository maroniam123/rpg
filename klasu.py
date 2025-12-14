# это файл для классов и обектов
import random

class Weapons:

    def __init__(self,penetration, attack, name, perception, intelligence, quantity):
        self.penetration = penetration
        self.attack = attack
        self.name = name
        self.perception = perception
        self.intelligence = intelligence
        self.quantity = quantity

knife = Weapons(48,12,"нож",10,10,1)
sward = Weapons(70,35,"мечь",10,10,6)
mace = Weapons(60,30, "булава",10,10,5)
fragment = Weapons(1,10,"осколок бездны",1,1,1)

win_herro = False
num_fi = 0

class Herro:
    def __init__(self,hp, name, atack, armor, mana):
        self.hp = hp
        self.name = name
        self.item = [knife,sward,mace]
        self.del_wep = []
        self.name_weapon = []
        self.atack = atack
        self.armor = armor
        self.mana = mana
    

    def fight(self,enemy,num_fi):# просто бой
        num_fi = 0
        
        us_us_we = False
        

        while self.hp >= 0 or enemy.hp >= 0:
            print(f"Наше HP: {self.hp} | HP противника: {enemy.hp}")
            
            if self.hp <= 0:
                print("вы проиграли")
                return win_herro

            elif enemy.hp <= 0:
                print("противник проиграл")
                win_herro = True
                return win_herro


            else:
                us_us_we = False
                self.atack = 60 if random.randint(1,4) == 4  else 40
                num_fi += 1

                if num_fi > 3 and num_fi <= 5:
                    self.atack = 37
                elif num_fi > 5:
                    self.atack = 33
                print(f"ваш голый урон равняетса {self.atack}")
                # атака героя
                #==============================================
                self.name_weapon.clear()
                for a in self.item:
                    if a.quantity > 0:
                        self.name_weapon.append(a.name)

                us_ch_we = input(f"вот список доступных оружей {self.name_weapon}, хотите что-то использовать? ")

                if us_ch_we == "да":
                    choi_weap = input(f"что вы хотите использовать? ")
                    for j in self.item:

                        if j.name == choi_weap:
                            if j.quantity > 0:
                                j.quantity -= 1
                                self.atack += j.attack
                                print(f"к вашей атаке прибавилось {j.attack}")
                                us_us_we = True
                                break

                    else:
                        print("Вы ввели не коректно название либо данного снаряжения у вас нет поэтому вы будете атакавать без оружея.")
                elif us_ch_we == "нет":
                    print("ок")
                #==============================================
                if us_us_we:
                    if enemy.armor > j.penetration:
                        print("атака не прошла!")
                    elif enemy.armor < j.penetration:

                        enemy.hp -= (self.atack - enemy.armor)
                        print(f"вы нанесли {self.atack - enemy.armor} урона")

                else:
                    if enemy.armor > self.atack:
                        print("атака не прошла!")
                    elif enemy.armor < self.atack:
                        enemy.hp -= (self.atack - enemy.armor)
                        print(f"вы нанесли {self.atack - enemy.armor} урона")

                # атака противника

                for enemy_weap in enemy.item:
                    enemy_max_atac = []
                    enemy_max_atac.append(enemy_weap.atack)
                    enemy.atack += max(enemy_max_atac)

                if self.armor > enemy.atack:
                    print("атака противника не прошла!")
                elif self.armor < enemy.atack:
                    self.hp -= enemy.atack - enemy.armor
                    print(f"вам достался урон в размере {enemy.atack - enemy.armor}")
    
    def fight_with_we(self, enemy):

        while self.hp > 0 and enemy.hp > 0:
            print(f"Наше HP: {self.hp} | HP противника: {enemy.hp}")

            #просто атака для этого боя
            base_atk = 55 + random.randint(0,10)
            if self.hp <= 0:
                return False

            #оружее
            self.name_weapon.clear()
            for a in self.item:
                if a.quantity > 0:
                    self.name_weapon.append(a.name)

            us = input(f"вот список доступных оружий {self.name_weapon}, хотите что-то использовать? ")

            bonus = 0

            if us == "да":
                cho = input("что хотите использовать? ")
                for w in self.item:
                    if w.name == cho and w.quantity > 0:
                        w.quantity -= 1
                        bonus = w.attack
                        break

            #наша атака
            tot = base_atk + bonus
            if tot < 0:
                print("атака не прошла")

            else: 
                enemy.hp -= tot - enemy.armor

            #чясть урона нам
            if bonus > 0:
                self.hp -= int(tot * 0.1)
                print(f"наш урон отражён частично по нам!{int(tot * 0.1)}")

            print(f"мы нанесли {tot - enemy.armor} урона")

            if enemy.hp <= 0:
                print("противник проиграл")
                return True

            #атака врага
            
            
            self.hp -= enemy.atack - self.armor
            print(f"враг нанёс нам {enemy.atack - self.armor}")
  
    def fight_two_monk(self, monk_atk, monk_prot):

        while self.hp > 0 and (monk_atk.hp > 0 or monk_prot.hp > 0):
            print(f"Наше HP: {self.hp} | Атакующий: {monk_atk.hp} | Защитник: {monk_prot.hp}")

            #кого атакуем
            target = None
            if self.hp <= 0:
                return False

            if monk_prot.hp > 0:
                print("1) Монах защиты")
            if monk_atk.hp > 0:
                print("2) Монах атаки")

            choose = input("кого атаковать ")

            if choose == "1" and monk_prot.hp > 0:
                target = monk_prot
            elif choose == "2" and monk_atk.hp > 0:
                target = monk_atk
            else:
                continue

            #наша атака
            base = 40 + random.randint(0,10)

            #оружие
            self.name_weapon.clear()
            for a in self.item:
                if a.quantity > 0:
                    self.name_weapon.append(a.name)

            us = input(f"вот список доступных оружий {self.name_weapon}, хотите что-то использовать? ")
            bonus = 0
            if us == "да":
                we = input("что хотите использовать? ")
                for w in self.item:
                    if w.name == we and w.quantity > 0:
                        w.quantity -= 1
                        bonus = w.attack
                        break

            tot = base + bonus
            if tot < 0:
                print("атака не прошла")

            else: 
                target.hp -= tot - target.armor
                print(f"мы нанесли {tot - target.armor} урона")

            #атакует монах

            if monk_atk.hp > 0:

                self.hp -= monk_atk.atack - self.armor
                print(f"монах атаки нанёс {monk_atk.atack - self.armor}")
            else:
                return True

    def fight_boss(self,enemy):# бой с финальным боссом
        sward.quantity += 3
        mace.quantity += 2

        while self.hp > 0 and enemy.hp > 0:
            print(f"\nНаше HP: {self.hp} | HP босса: {enemy.hp}")

            #наша атака
            if self.hp <= 0:
                return False
            #базавая атака для боя с босом
            base = 45 + random.randint(0,15)
            bonus = 0#от оружия

            self.name_weapon.clear()
            for a in self.item:
                if a.quantity > 0:
                    self.name_weapon.append(a.name)

            us = input(f"вот список доступных оружий {self.name_weapon}, хотите что-то использовать? ")

            if us == "да":
                ww = input("что хотите использовать? ")
                for w in self.item:
                    if w.name == ww and w.quantity > 0:
                        w.quantity -= 1
                        bonus = w.attack
                        break

            tot = base + bonus
         
            if (tot - enemy.armor) <= 0:
                print("атака не прошла") 
            else:
                enemy.hp -= tot - enemy.armor 
                print(f"мы нанесли {tot - enemy.armor }")

            if enemy.hp <= 0:
                return True

            #атака босса
            self.hp -= enemy.atack - self.armor
            print(f"босс нанёс {enemy.atack - self.armor}")

class Enemy:
    def __init__(self, hp, atack, armor, name):
        self.hp = hp
        self.item = []
        self.atack = atack
        self.armor = armor
        
        self.name = name

first_enemy = Enemy(0,0,0,"first enemy")
second_enemy = Enemy(150,55,30,"second enemy")
boss = Enemy(130,55,40,"boss")
monk_atack = Enemy(90,55,25,"monk attack")
monk_prot = Enemy(120,20,45,"Monk of Protection")