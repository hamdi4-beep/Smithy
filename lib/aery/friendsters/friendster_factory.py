from lib.aery.friendsters.friendster import Friendster
from lib.tools.standard import *


class FriendsterFactory:
    def __init__(self, directory, brain_factory: BrainFactory):
        self.directory = directory
        self.brain_factory = brain_factory

    def __iter__(self):
        return self._generate_friendsters()

    def __len__(self):
        return len(self.brain_factory)

    def _generate_friendsters(self):
        for root, dirs, files in os.walk(self.directory):
            for index, file in enumerate(files):
                if file.endswith(".md"):
                    path = os.path.join(root, file)
                    with open(path, 'r', encoding='utf-8') as f:
                        text = f.read()
                    if index >= self.brain_factory.number_of_brains:
                        print(f"Out of brains. Stopping on {file}")
                        break
                    brain = self.brain_factory[index]
                    brain.read_text(text)

                    extroversion = chaos_helper.so_random()
                    # Make extroversion randomly negative (introversion)
                    extroversion_sign = -1 if chaos_helper.so_random() > 0.5 else 1
                    extroversion *= extroversion_sign
                    yield Friendster(brain=brain, extroversion=extroversion)


if __name__ == "__main__":
    change_to_project_root()
    directory = "../../Obsidian"
    print(os.listdir(directory))
    brain_factory = BrainFactory(number_of_brains=5000)
    friendster_factory = FriendsterFactory(directory, brain_factory)

    for friendster in friendster_factory:
        print(friendster)
