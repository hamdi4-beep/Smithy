"""
A script for running a physics simulation

Unused Imports: (Storing these here because we will likely need them later
# import time # Primarily for time.sleep
# import os # Primarily for interacting with the filesystem
# from tqdm import tqdm # For progress bars

#Our imports

import lib.tools.exceptions as local_exceptions
"""

import random
from abc import ABC, abstractmethod

OUTLINE_COLOR = "black"
FILL_COLOR = "black"
RADIUS = 5
PADDING = 40
BOUNDARY_OFFSET = 2 * PADDING


class Shape(ABC):
    """
    Abstract Base Class for all Shape objects.
    """

    @abstractmethod
    def draw(self, draw):
        """
        Draws the shape. Each shape must implement their own draw functionality.
        :param draw: Draw object which performs the drawing.
        """
        pass


class Rectangle(Shape):
    """
    Rectangle shape object.
    """

    def __init__(self, x, y, width, height):
        """
        Initializes rectangle with given width and height.
        :param width: Width of the rectangle.
        :param height: Height of the rectangle.
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def draw(self, draw):
        """
        Draws the rectangle.
        :param draw: Draw object which performs the drawing.
        """
        draw.rectangle([(self.x, self.y), (self.x + self.width, self.y + self.height)], outline=OUTLINE_COLOR)


class Dot(Shape):
    """
    Dot shape object.
    """

    def __init__(self, x, y):
        """
        Initializes dot at given position.
        """
        self.x = x
        self.y = y

    def draw(self, draw):
        """
        Draws the dot.
        :param draw: Draw object which performs the drawing.
        """
        draw.ellipse([(self.x - RADIUS, self.y - RADIUS), (self.x + RADIUS, self.y + RADIUS)], fill=FILL_COLOR)


class ImageManager:
    """
    Handles all image related operations including storing and drawing shapes.
    """

    def __init__(self):
        self.shapes = []

    def add_shape(self, shape: Shape):
        """
        Appends a shape to the list of shapes.
        """
        self.shapes.append(shape)

    def draw(self, draw):
        """
        Draws all the shapes using the passed Draw object.
        """
        for shape in self.shapes:
            shape.draw(draw)


class Simulation:
    """
    Runs the simulation loop.
    """

    def __init__(self, width, height, dx, dy, image_manager: ImageManager):
        """
        Initializes the simulation with given dimensions and motion parameters.
        """
        self.x = random.randint(PADDING, width - PADDING)
        self.y = random.randint(PADDING, height - PADDING)
        self.dx = dx
        self.dy = dy
        self.image_manager = image_manager

    def move(self):
        """
        Changes the position using defined motion parameters.
        """
        self.x += self.dx
        self.y += self.dy
        self.apply_physics()

    def apply_physics(self, img_size):
        """
        Applies the boundary conditions and updates motion parameters accordingly.
        """
        width, height = img_size
        if self.x <= PADDING or self.x >= width - PADDING:
            self.dx *= -1
        if self.y <= PADDING or self.y >= height - PADDING:
            self.dy *= -1
        self.image_manager.add_shape(Dot(self.x, self.y))


class Game:
    """
    Manages the game state including multiple simulations.
    """

    def __init__(self):
        self.simulations = []

    def add_simulation(self, simulation: Simulation):
        """
        Adds a simulation instance to the game.
        """
        self.simulations.append(simulation)


class God:  # The main handler for all our games
    """
    God class which acts as the overall manager for all games.
    """

    def __init__(self):
        self.games = []

    def add_game(self, game: Game):
        """
        Adds a game instance to be managed.
        """
        self.games.append(game)
