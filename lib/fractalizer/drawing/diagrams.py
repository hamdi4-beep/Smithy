# TODO: Docstring
from typing import List

from PIL.Image import Image

# gotta find and read these
from lib.fractalizer.drawing.image_manager import ImageManager
from lib.fractalizer.drawing.panes import Pane, SquareGridPane, CenteredSquarePane
from lib.kaizen.decorators.main import kaizenify


# that's a lot of code

class Diagram:
    # TODO: Docstring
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

    def generate_image(self):
        # TODO: Docstring
        image = self.image_manager.img
        for pane in self.panes:
            pane.image.show(f"{pane.x_coordinate}, {pane.y_coordinate}")
            Image.paste(image, pane.image, pane.position)

        return image


class ChaosScope(Diagram):
    # TODO: Docstring
    @kaizenify
    def __init__(self, panes: List[Pane] = None, image_manager: ImageManager = None, columns=3, rows=3, gutter=10):
        super().__init__(panes, image_manager)

        left_pane_area = (self.image_manager.img.width // 2, self.image_manager.img.height)
        right_pane_area = left_pane_area
        self.panes = [None, None]
        self.panes[0] = CenteredSquarePane(left_pane_area, color="red", gutter=gutter)
        self.panes[1] = SquareGridPane(right_pane_area, color="green", rows=rows, columns=columns, gutters=gutter)


if __name__ == "__main__":
    # TODO: Docstring
    # Creating a ChaosScope instance
    image_manager = ImageManager(longest_side=10_000, background_color="white")
    chaos_scope = ChaosScope(image_manager=image_manager)

    # Generating the image
    final_image = chaos_scope.generate_image()

    # Display the generated image in PyCharm's built-in plot viewer
    final_image.show("Chaos")
