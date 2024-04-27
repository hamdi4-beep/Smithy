from PIL import Image, ImageDraw
from lib.fractalizer.drawing.shapes import Shape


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
            shape.draw(self.draw)



