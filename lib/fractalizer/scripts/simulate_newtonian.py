import os

from PIL import Image, ImageDraw
from tqdm import tqdm

import lib.fractalizer.shapes as shapes
# Our imports
import lib.tools.files as file_tools


class ImageManager:
    def __init__(self, width=400, height=300):
        self.width = width
        self.height = height
        self.img = Image.new("RGB", (width, height), "white")
        self.shapes = [shapes.Rectangle(width, height), shapes.Dot(width, height)]


class Simulation:
    def __init__(self, image_manager: ImageManager, output_path="tmp"):
        self.manager = image_manager
        self.i = 0
        self.output_path = output_path
        file_tools.upsert_path(self.output_path)

    def step(self):
        img_copy = self.manager.img.copy()
        draw = ImageDraw.Draw(img_copy)
        for shape in self.manager.shapes:
            shape.move()
            shape.apply_physics((self.manager.width, self.manager.height))
            shape.draw(draw)
        self.i += 1
        return img_copy

    def write(self, img_copy):
        file_number = str(self.i).zfill(3)
        filepath = os.path.join(self.output_path, f'{file_number}.png')
        img_copy.save(filepath)

    def run(self, steps=1000, save=False):
        for step in tqdm(range(steps)):
            img_copy = self.step()
            if save:
                self.write(img_copy)


if __name__ == "__main__":
    file_tools.change_to_project_root()
    manager = ImageManager()
    simulation = Simulation(manager)
    simulation.run()
