# TODO: Docstring
from typing import List

from PIL.Image import Image

# gotta find and read these
from lib.fractalizer.drawing.image_manager import ImageManager
from lib.fractalizer.drawing.panes.base import Pane
from lib.fractalizer.drawing.panes.centered_square import CenteredSquarePane
from lib.fractalizer.drawing.panes.square_grid import SquareGridPane
from lib.kaizen.decorators.kaizenify import kaizenify
from lib.tools.file_tools.files import change_to_project_root


class Diagram:
    """
    Initialize a Diagram instance.

    :param panes: Optional list of Panes. If not provided, an empty list is used.
    :param image_manager: Optional ImageManager instance. If not provided, a new ImageManager instance is created.
    """

    @kaizenify
    def __init__(self, panes: List[Pane] = None, image_manager: ImageManager = None):
        if panes is None:
            self.panes = []
        else:
            self.panes = panes

        if image_manager is None:
            self.image_manager = ImageManager()
        else:
            self.image_manager = image_manager

    @property
    def image(self):
        return self.image_manager.img

    def generate_image(self):
        """
            Generate Image.

            Generate an image by combining multiple pane images into a single image.

            :return: The generated image.
            """
        image = self.image_manager.img

        for pane in self.panes:
            pane.paste()
            Image.paste(self.image, pane.image, (pane.x_coordinate, pane.y_coordinate))

        return image


class ChaosScope(Diagram):
    @kaizenify
    def __init__(self, panes: List[Pane] = None, image_manager: ImageManager = None, columns=3, rows=3, gutter=1):
        super().__init__(panes, image_manager)

        half_width = self.image_manager.img.width // 2
        half_height = self.image_manager.img.height // 2
        left_pane_area = (half_width, self.image_manager.img.height)
        right_pane_area = left_pane_area

        self.panes = [None, None]

        self.panes[0] = CenteredSquarePane(left_pane_area, color="red", gutter=gutter)
        self.panes[1] = SquareGridPane(right_pane_area,
                                       color="blue",
                                       rows=rows,
                                       columns=columns,
                                       gutters=gutter,
                                       x_coordinate=half_width, )


if __name__ == "__main__":
    change_to_project_root()
    image_manager = ImageManager(longest_side=10_000, background_color="white")
    chaos_scope = ChaosScope(image_manager=image_manager)

    final_image = chaos_scope.generate_image()

    final_image.save('tmp/final_image.jpg')
    final_image.show()
