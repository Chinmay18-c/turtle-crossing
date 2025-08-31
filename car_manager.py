import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager:
    def __init__(self):
        self.all_cars = []
        self.car_speed = STARTING_MOVE_DISTANCE
        self.spawn_chance = 10
        self.generate_initial_cars()

    def generate_initial_cars(self, count=10):
        for _ in range(count):
            self.create_initial_car()

    def create_initial_car(self):
        new_car = Turtle("square")
        new_car.shapesize(stretch_len=2, stretch_wid=1)
        new_car.penup()
        new_car.color(random.choice(COLORS))
        random_x = random.randint(-280, 280)
        random_y = random.randint(-250, 250)
        new_car.goto(random_x, random_y)
        self.all_cars.append(new_car)

    def create_car(self):
        random_chance = random.randint(1, self.spawn_chance)
        if random_chance == 1:
            new_car = Turtle("square")
            new_car.shapesize(stretch_len=2, stretch_wid=1)
            new_car.penup()
            new_car.color(random.choice(COLORS))
            random_y = random.randint(-250, 250)
            new_car.goto(300, random_y)
            self.all_cars.append(new_car)

    def move_cars(self):
        for car in self.all_cars:
            car.backward(self.car_speed)
            if car.xcor() < -320:
                new_y = random.randint(-250, 250)
                car.goto(320, new_y)

    def level_up(self):
        self.car_speed += MOVE_INCREMENT
        if self.spawn_chance > 5:
            self.spawn_chance -= 1
        self.generate_initial_cars(count=3)
