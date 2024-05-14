from abc import ABC, abstractmethod

from lib.tools.file_tools.files import make_path_exist


class KankeiVisualizer(ABC):
    """
    This class defines the interface, this is what we can test against
    it if fails the contract defined in the ABCs, we call it a
    test failure
    """

    def __init__(self, kankei_instance, image_directory):
        self.kankei = kankei_instance
        self.image_directory = make_path_exist(image_directory)

    @abstractmethod
    def visualize_network(self, graph=None, n=0):
        pass

    @abstractmethod
    def sample_and_visualize_subgraph(self, sample_size=10, experiment_number=0):
        pass
