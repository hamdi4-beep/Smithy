from lib.fractalizer.drawing.panes.base import Pane
from lib.fractalizer.drawing.panes.centered_square import CenteredSquarePane
from lib.kaizen.decorators.kaizenify import kaizenify


class SquareGridPane(Pane):
    @kaizenify
    def __init__(self, area, color, rows, columns, gutters, x_coordinate=0, y_coordinate=0, background_color="white"):
        super().__init__(area, color=color, x_coordinate=x_coordinate, y_coordinate=y_coordinate)
        if self.panes is None:
            self.panes = []  # Anneal types should do this, but it isn't
        self.rows = rows
        self.columns = columns
        self.gutters = gutters
        self.calculate_panes()

    def calculate_panes(self):
        total_width, total_height = self.area
        pane_width = (total_width - self.gutters * (self.columns + 1)) // self.columns
        pane_height = (total_height - self.gutters * (self.rows + 1)) // self.rows

        for i in range(self.rows):
            for j in range(self.columns):
                pane_x = j * (pane_width + self.gutters) + self.gutters
                pane_y = i * (pane_height + self.gutters) + self.gutters
                pane = CenteredSquarePane((pane_width, pane_height),
                                          background_color="white",
                                          color=self.color,
                                          gutter=self.gutters,
                                          x_coordinate=pane_x,
                                          y_coordinate=pane_y
                                          )
                self.panes.append(pane)
