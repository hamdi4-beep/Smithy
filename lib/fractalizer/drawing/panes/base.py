from typing import List

from PIL import Image
from PIL.ImageDraw import Draw

from lib.fractalizer.drawing.image_manager import ImageManager
from lib.kaizen.decorators.kaizenify import kaizenify
from lib.tools.cli import dprint


class Pane:
    """
    The `Pane` class represents a rectangular area that can be displayed on a screen. It is used to create graphical user interfaces (GUIs) by dividing the screen into multiple panes.

    Initialization:
        The `Pane` class constructor takes the following parameters:
        - `area` (tuple): Specifies the dimensions (width and height) of the pane.
        - `x_coordinate` (int): The x-coordinate of the top-left corner of the pane within the screen. Default is 0.
        - `y_coordinate` (int): The y-coordinate of the top-left corner of the pane within the screen. Default is 0.
        - `color` (str): The background color of the pane. Default is "white".
        - `panes` (List[Pane]): A list of child panes contained within this pane. Default is `None`.

    Attributes:
        - `width` (int): The width of the pane.
        - `height` (int): The height of the pane.
        - `area` (tuple): The dimensions of the pane as a tuple.
        - `color` (str): The background color of the pane.
        - `image_manager` (ImageManager): An instance of the `ImageManager` class used to manage the image representation of the pane.
        - `x_coordinate` (int): The x-coordinate of the top-left corner of the pane within the screen.
        - `y_coordinate` (int): The y-coordinate of the top-left corner of the pane within the screen.
        - `panes` (List[Pane]): A list of child panes contained within this pane.

    Methods:
        - `draw()`: Draws the pane on the screen using the `image_manager` instance. It fills the pane with the specified background color.

    """

    @kaizenify
    def __init__(self, area: tuple, x_coordinate=0, y_coordinate=0, background_color="white", color="red",
                 panes: List = None):
        if panes is None:
            self.panes = []  # Anneal types should do this, but it isn't
        else:
            self.panes = panes
        self.width, self.height = area
        self.area = area
        self.color = color
        self.image_manager = ImageManager(width=self.width, height=self.height, background_color=background_color)
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.image = self.image_manager.img

    def draw(self):
        draw = Draw(self.image_manager.img)
        corners = self.calculate_corners()
        xy = [(corners['top']['left']), (corners['bottom']['right'])]
        dprint(f'XY: {xy}')
        draw.rectangle(xy, fill=self.color)

    def calculate_corners(self):
        corners = {
            "top": {
                "left": (self.x_coordinate, self.y_coordinate),
            },
            "bottom": {
                "right": (self.x_coordinate + self.width, self.y_coordinate + self.height),
            }
        }
        return corners

    def paste(self):
        if self.panes:
            for subpane in self.panes:
                subpane.paste()
                dprint(
                    f"Image "
                    f"of dimensions {self.width},  {self.height} "
                    f"at coordinates ({subpane.x_coordinate}, {subpane.y_coordinate}) "
                    f"is having image of dimensions {subpane.width, subpane.height} pasted "
                    f"at coordinates ({subpane.x_coordinate}, {subpane.y_coordinate})"
                )
                Image.Image.paste(self.image, subpane.image, (subpane.x_coordinate, subpane.y_coordinate))
        else:
            dprint("No subpanes to paste!")
