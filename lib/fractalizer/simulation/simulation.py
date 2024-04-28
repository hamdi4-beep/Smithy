"""
A script for running a physics simulation

Unused Imports: (Storing these here because we will likely need them later
# import time # Primarily for time.sleep

#Our imports

import lib.tools.exceptions as local_exceptions
"""
import os  # Primarily for interacting with the filesystem

from PIL import ImageDraw
from tqdm import tqdm  # For progress bars

# Our Imports
import lib.tools.files as file_tools
from lib.fractalizer.drawing.diagrams import ChaosScope
from lib.fractalizer.drawing.image_manager import ImageManager


class Simulation:
    def __init__(self, image_manager: ImageManager, output_path="tmp"):
        self.manager = image_manager
        self.i = 0
        self.output_path = output_path
        file_tools.upsert_path(self.output_path)

    def step(self):
        img_copy = self.manager.img.copy()
        draw = ImageDraw.Draw(img_copy)
        self.manager.draw(draw)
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
    # Creating a ChaosScope instance
    image_manager = ImageManager(longest_side=10_000, background_color="white")
    chaos_scope = ChaosScope(image_manager=image_manager)

    # Create a Simulation instance
    simulation = Simulation(image_manager=image_manager)

    # Generating the image
    final_image = chaos_scope.generate_image()

    # Display the generated image in PyCharm's built-in plot viewer
    final_image.show("Chaos")



    # Run the simulation
    simulation.run(steps=1000, save=True)
