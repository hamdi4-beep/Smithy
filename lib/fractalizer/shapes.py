import random
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def draw(self, draw):
        pass

    @abstractmethod
    def move(self):
        pass

    @abstractmethod
    def apply_physics(self, img_size):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.coords = [(20, 20), (width - 20, height - 20)]

    def draw(self, draw):
        draw.rectangle(self.coords, outline="black")

    def move(self):
        pass  # No Movement

    def apply_physics(self, img_size):
        pass  # No Collision


class Dot(Shape):
    def __init__(self, width, height):
        self.x = random.randint(40, width - 40)  # Random initial position inside the shape
        self.y = random.randint(40, height - 40)
        self.dx = random.choice([-1, 1])  # Random initial direction
        self.dy = random.choice([-1, 1])

    def draw(self, draw):
        draw.ellipse([(self.x - 5, self.y - 5), (self.x + 5, self.y + 5)], fill="black")

    def move(self):
        self.x += self.dx
        self.y += self.dy

    def apply_physics(self, img_size):
        width, height = img_size
        # Check if the dot hits the walls of the shape
        if self.x <= 40 or self.x >= width - 40:
            self.dx *= -1
        if self.y <= 40 or self.y >= height - 40:
            self.dy *= -1
