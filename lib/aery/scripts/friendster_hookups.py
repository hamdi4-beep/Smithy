import random

from lib.aery.friendsters.friendster import Friendster
from lib.tools.godokenkyu import Combinations
from lib.tools.standard import *

if __name__ == '__main__':
    for i in range(3):
        # Initialize the brains and dice outside of the class to persist state across commands
        brains = [brain for brain in BrainVendor(make_path_exist(relative_project_temp_path(), 'brains'))]
        friendsters = [Friendster(brain) for brain in brains]

        combos = Combinations(friendsters, 2)
        for _ in tqdm(range(12), 'Hooking up Friendsters'):
            partnerA, partnerB = combos.random_selection()
            new_friendster = Friendster(partnerA.brain.combine(partnerB.brain))
            new_friendster.common_words = (list(set(partnerA.common_words + partnerB.common_words)))
            random.shuffle(new_friendster.common_words)
            new_friendster.save()
