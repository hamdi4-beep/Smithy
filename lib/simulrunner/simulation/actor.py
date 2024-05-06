from lib.fractalizer.drawing.image_manager import ImageManager
from lib.kaizen.decorators.kaizenify import kaizenify
from lib.simulrunner.simulation.physics.position import Derek


class Actor:
    """
    Actor class.
    """

    @kaizenify
    def __init__(self, coordinates: Derek, delta: Derek,
                 image_manager: ImageManager):
        """
        Initializes the actor with given position and motion parameters.
        """
        self.coordinates = coordinates
        self.delta = delta
        self.image_manager = image_manager
