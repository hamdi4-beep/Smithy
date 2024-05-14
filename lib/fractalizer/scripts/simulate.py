import random

from lib.simulrunner.simulation import Actor

if __name__ == "__main__":
    # Create an ImageManager2 instance
    image_manager = ImageManager()

    # Define kankei_force_simulation parameters
    width = 800  # replace with actual value
    height = 600  # replace with actual value
    dx = 10  # displacement in x_coordinate-axis
    dy = 10  # displacement in y_coordinate-axis

    # Create Actor instances
    x_start = random.randint(PADDING, width - PADDING)
    y_start = random.randint(PADDING, height - PADDING)
    actor = Actor(x_start, y_start, dx, dy, image_manager)

    # Create a Game instance and add actor to it
    simulation = Simulation()
