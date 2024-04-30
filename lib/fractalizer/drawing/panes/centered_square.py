from lib.fractalizer.drawing.panes.base import Pane
from lib.kaizen.decorators.kaizenify import kaizenify


class CenteredSquarePane(Pane):
    @kaizenify
    def __init__(self, area, color, gutter, x_coordinate=0, y_coordinate=0, background_color="white"):
        super().__init__(area=area, background_color=background_color, color=color, x_coordinate=x_coordinate,
                         y_coordinate=y_coordinate)
        if self.panes is None:
            self.panes = []  # Anneal types should do this, but it isn't
        self.gutter = gutter
        self.calculate_pane()

    def calculate_pane(self):
        total_width, total_height = self.area
        min_length = min(total_width, total_height) - 2 * self.gutter
        start_x = (total_width - min_length) // 2
        start_y = (total_height - min_length) // 2
        self.square_pane = Pane(area=(min_length, min_length),
                                x_coordinate=start_x + self.x_coordinate,
                                y_coordinate=start_y + self.y_coordinate,
                                color=self.color)
        self.square_pane.draw()
        self.panes.append(self.square_pane)
