# TODO: Docstring
from PIL.ImageDraw import Draw

from lib.fractalizer.drawing.image_manager import ImageManager
from lib.fractalizer.drawing.shapes import Rectangle


class Pane:
    # TODO: Docstring
    def __init__(self, area, x_coordinate=0, y_coordinate=0, color="white"):
        # TODO: Docstring
        self.area = area
        self.width, self.height = area
        self.image_manager = ImageManager(width=self.width, height=self.height)
        self.color = color
        self.panes = []
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate

    def add_pane(self, pane):
        # TODO: Docstring
        self.panes.append(pane)

    def draw(self, ):
        # TODO: Docstring
        draw = Draw(self.image_manager.img)
        # Draw the pane itself
        rectangle = Rectangle(self.x_coordinate, self.y_coordinate, *self.area)
        rectangle.draw(draw)

        # Draw the sub-panes
        for pane in self.panes:
            pane.draw(draw)

    @property
    def image(self):
        return self.image_manager.img

    @property
    def position(self):
        return self.x_coordinate, self.y_coordinate


class SquareGridPane(Pane):
    # TODO: Docstring
    def __init__(self, area, color, rows, columns, gutters):
        super().__init__(area, color=color)
        # TODO: Docstring
        self.rows = rows
        self.columns = columns
        self.gutters = gutters

        self.calculate_panes()

    def calculate_panes(self):
        # TODO: Docstring
        total_width, total_height = self.area
        pane_width = (total_width - self.gutters * (self.columns + 1)) // self.columns
        pane_height = (total_height - self.gutters * (self.rows + 1)) // self.rows

        for i in range(self.rows):
            for j in range(self.columns):
                pane_x = 0 + j * (pane_width + self.gutters) + self.gutters
                pane_y = 0 + i * (pane_height + self.gutters) + self.gutters
                pane_area = (pane_x + pane_width, pane_y + pane_height)
                pane = Pane(pane_area, x_coordinate=pane_x, y_coordinate=pane_y)
                self.add_pane(pane)


class CenteredSquarePane(Pane):
    # TODO: Docstring
    def __init__(self, area, color, gutter, x_coordinate=0, y_coordinate=0):
        super().__init__(area=area, color=color, x_coordinate=x_coordinate, y_coordinate=y_coordinate)
        # TODO: Docstring
        self.gutter = gutter  # Defined the gutter here
        self.calculate_pane()

    def calculate_pane(self):
        total_width, total_height = self.area
        # TODO: Docstring
        lengths = [total_width, total_height]
        min_length = min(lengths) - 2 * self.gutter

        start_x = (total_width - min_length) / 2
        start_y = (total_height - min_length) / 2
        self.square_pane = Pane((min_length, min_length), start_x, start_y, self.color)
        self.add_pane(self.square_pane)
