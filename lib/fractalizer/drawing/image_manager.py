from PIL import Image, ImageDraw

from lib.fractalizer.drawing.shapes import Shape


class ImageManager:
    """
    Handles all image related operations including storing and drawing shapes.
    Also responsible for creating a new image with specified aspect_ratio, longest_side,
    orientation and background color.
    """

    def __init__(self, aspect_ratio="16:9", longest_side=1000, orientation="landscape",
                 background_color: str = "white"):
        self.shapes = []
        self.width, self.height = self.calculate_dimensions(aspect_ratio, longest_side, orientation)
        self.img = Image.new("RGB", (self.width, self.height), background_color)

    def calculate_dimensions(self, aspect_ratio: str, longest_side: int, orientation: str):
        """
        Calculates the dimensions of the image based on the provided aspect ratio, longest side, and orientation.
        """
        ratio_parts = list(map(int, aspect_ratio.split(':')))
        if orientation.lower() == 'landscape':
            width = longest_side
            height = int(longest_side * ratio_parts[1] / ratio_parts[0])
        else:
            height = longest_side
            width = int(longest_side * ratio_parts[0] / ratio_parts[1])
        return width, height

    def add_shape(self, shape: Shape):
        """
        Appends a shape to the list of shapes.
        """
        self.shapes.append(shape)

    def draw(self, draw: ImageDraw.Draw):
        """
        Draws all the shapes on the image.
        """
        for shape in self.shapes:
            shape.draw(draw)
