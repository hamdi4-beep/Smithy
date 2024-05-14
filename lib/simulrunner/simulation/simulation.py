"""
A script for running a physics kankei_force_simulation

Unused Imports: (Storing these here because we will likely need them later
# import time # Primarily for time.sleep

#Our imports

import lib.tools.exceptions as local_exceptions
"""
from PIL import ImageDraw

from lib.fractalizer.drawing.image_manager import ImageManager
# Our Imports
from lib.tools.standard import *


class Simulation:
    def __init__(self, image_manager: ImageManager, output_path="now"):
        self.manager = image_manager
        self.i = 0
        if output_path == "now":
            output_path = datetime.datetime.now().strftime(not_isoformat)
        self.draw = None
        self.output_path = make_path_exist(relative_project_temp_path(), 'kankei_force_simulation', output_path)

    def step(self):
        img_copy = self.manager.img.copy()
        # We don't need to simulate at arbitarily small intervals
        # We just have to be able to introspect inside of them
        # We also
        self.i += 1
        return img_copy

    def write(self, img_copy):
        file_number = str(self.i).zfill(3)
        filepath = os.path.join(self.output_path, f'{file_number}.png')
        img_copy.save(filepath)

    def draw_frame(self):
        """
        This function does not need to be implemented
        :return:
        """
        pass

    def run(self, steps=1000, save=False):
        img_copy = self.manager.img.copy()
        self.draw = ImageDraw.Draw(img_copy)
        for step in tqdm(range(steps)):
            img_copy = self.step()
            self.draw = ImageDraw.Draw(img_copy)
            self.step()
            if save:
                self.write(img_copy)


if __name__ == "__main__":
    # Creating a ChaosScope instance
    image_manager = ImageManager(longest_side=10_000, background_color="white")

    # Create a Simulation instance
    simulation = Simulation(image_manager=image_manager)

    # Run the kankei_force_simulation
    simulation.run(steps=1000, save=True)
