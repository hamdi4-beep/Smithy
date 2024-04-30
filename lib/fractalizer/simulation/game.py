from lib.fractalizer.simulation.actor import Actor


class Game:
    """
    Manages the game state including multiple actors.
    """

    def __init__(self):
        self.actors = []

    def add_actor(self, actor: Actor):
        """
        Adds an actor instance to the game.
        """
        self.actors.append(actor)

    def run(self, img_size):
        """
        Runs the game by making each actor act.
        """
        for actor in self.actors:
            actor.act(img_size)
