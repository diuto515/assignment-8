import random

class Car:
    def __init__(self, name):
        self.name = name
        self.speed = 0
        self.distance = 0

    def drive(self):
        change = random.randint(-10, 15)
        self.speed = max(0, self.speed + change)
        self.distance += self.speed