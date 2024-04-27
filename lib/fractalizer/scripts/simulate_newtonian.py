import os

from PIL import Image, ImageDraw
from tqdm import tqdm

# Our imports
import lib.tools.files as file_tools


class ImageManager:
    def __init__(self, width=400, height=300, background_color="white"):
        self.width = width
        self.height = height
        self.img = Image.new("RGB", (width, height), background_color)
        self.shapes = []


class Simulation:
    def __init__(self, image_manager: ImageManager, output_path="tmp"):
        self.manager = image_manager
        self.i = 0
        self.output_path = output_path
        file_tools.upsert_path(self.output_path)

    def step(self):
        img_copy = self.manager.img.copy()
        for shape in self.manager.shapes:
            shape.draw()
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
    simulation = Simulation(manager, output_path="tmp/simulation")
    simulation.run(save=True)
