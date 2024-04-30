from lib.fractalizer.drawing.image_manager import ImageManager
from lib.fractalizer.simulation.space import NDimensionalCoordinates
from lib.kaizen.decorators.kaizenify import kaizenify


class Actor:
    """
    Actor class.
    """

    @kaizenify
    def __init__(self, coordinates: NDimensionalCoordinates, delta: NDimensionalCoordinates,
                 image_manager: ImageManager):
        """
        Initializes the actor with given position and motion parameters.
        """
        self.coordinates = coordinates
        self.delta = delta
        self.image_manager = image_manager
