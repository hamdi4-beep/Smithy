# TODO: Docstring
from abc import ABC, abstractmethod

from lib.fractalizer.drawing.stylesheet import OUTLINE_COLOR, FILL_COLOR, RADIUS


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

    def __init__(self, x_coordinate, y_coordinate, width, height):
        """
        Initializes rectangle with given width and height.
        :param width: Width of the rectangle.
        :param height: Height of the rectangle.
        """
        self.x = x_coordinate
        self.y = y_coordinate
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
