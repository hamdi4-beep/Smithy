from lib.tools.standard import *
import os
from lib.aery.brainiac.factory import BrainFactory


class Friendster:
    def __init__(self, brain):
        self.name = brain.name
        self.brain = brain

    def __repr__(self):
        return f"Friendster(name={self.name}, brain={self.brain})"

class FriendsterFactory:
    def __init__(self, directory, brain_factory):
        self.directory = directory
        self.brain_factory = brain_factory

    def __iter__(self):
        return self._generate_friendsters()

    def _generate_friendsters(self):
        for root, dirs, files in os.walk(self.directory):
            for index, file in enumerate(files):
                if file.endswith(".md"):
                    path = os.path.join(root, file)
                    with open(path, 'r', encoding='utf-8') as f:
                        text = f.read()
                    brain = self.brain_factory[index]
                    brain.read_text(text)
                    yield Friendster(brain=brain)

if __name__ == "__main__":
    change_to_project_root()
    directory = "../../Obsidian"
    print(os.listdir(directory))
    brain_factory = BrainFactory(number_of_brains=5000)
    friendster_factory = FriendsterFactory(directory, brain_factory)

    for friendster in friendster_factory:
        print(friendster)
