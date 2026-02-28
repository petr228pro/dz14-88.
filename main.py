import random

class Cat:
    def __init__(self, name):
        self.name = name
        self.gladness = 50
        self.satiety = 50

    def eat(self):
        print(f"🐟 {self.name} кушает...")
        self.satiety += 20
        self.gladness += 5

    def sleep(self):
        print(f"💤 {self.name} спит...")
        self.satiety -= 10
        self.gladness += 10

    def play(self):
        print(f"🧶 {self.name} играет...")
        self.satiety -= 15
        self.gladness += 20

    def status(self):
        print(f"📊 Статус: Радость = {self.gladness}, Сытость = {self.satiety}")

    def live_a_day(self, day):
        print(f"\n--- День {day} из жизни котика {self.name} ---")
        
        
        if self.satiety < 20:
            self.eat()
        elif self.gladness < 20:
            self.play()
        else:
            
            action = random.choice([self.eat, self.sleep, self.play])
            action()
            
        self.status()


my_cat = Cat("Барсик")
for day in range(1, 8): 
    my_cat.live_a_day(day)