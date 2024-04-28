from PIL import Image


class ImageManager:
    """
    Handles all image related operations including storing and drawing shapes.
    Also responsible for creating a new image with specified aspect_ratio, longest_side,
    orientation and background color.
    """

    def __init__(self, width=None, height=None, aspect_ratio="16:9", longest_side=1000, orientation="landscape",
                 background_color: str = "white"):
        self.shapes = []
        if width and height:
            self.dimensions = (width, height)
        else:
            self.dimensions = self.calculate_dimensions(aspect_ratio, longest_side, orientation)
        self.width, self.height = self.dimensions
        self.img = Image.new("RGB", (self.width, self.height), color=background_color)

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

