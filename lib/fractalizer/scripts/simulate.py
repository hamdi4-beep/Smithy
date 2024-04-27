import random

from lib.fractalizer.simulation.actor import Actor
from lib.fractalizer.simulation.game import Game

if __name__ == "__main__":
    # Create an ImageManager instance
    image_manager = ImageManager()

    # Define simulation parameters
    width = 800  # replace with actual value
    height = 600  # replace with actual value
    dx = 10  # displacement in x-axis
    dy = 10  # displacement in y-axis

    # Create Actor instances
    x_start = random.randint(PADDING, width - PADDING)
    y_start = random.randint(PADDING, height - PADDING)
    actor = Actor(x_start, y_start, dx, dy, image_manager)

    # Create a Game instance and add actor to it
    simulation = Simulation()