import itertools
import random
import time
from itertools import permutations

from lib.invokeautomater.constants import score_positive

MAX_CHARACTER_SITUATION_SQUARE_CAPACITY = 5  # Load test your machine if you want


class OptionsList:
    def __init__(self, *options, add_empty=True):
        self.options = [*options]
        if add_empty:
            self.options.append('')

    def __str__(self):
        choice = random.choice(self.options)
        if isinstance(choice, OptionsList):
            return str(choice)
        return choice


class Prompt:
    def __init__(self, characters, actions_or_situations='', add_empty_characters=False, add_empty_actions=True):
        character_permutations = permutations(characters, 2)
        character_pairs = [f'{character1},{character2}' for character1, character2 in character_permutations]
        self.subject = OptionsList(*characters,
                                   *character_pairs,
                                   add_empty=add_empty_characters)
        self.verb = OptionsList(*actions_or_situations, add_empty=add_empty_actions)
        self.prompt = f'{score_positive}, {self.subject}, {self.verb}'

    def __repr__(self):
        return str(self)

    def __str__(self):
        return str(self.prompt)


class PromptMixer:
    def __init__(self, characters=None, situations=None, situations_exclusions=None):
        # Initialize variables
        if situations_exclusions is None:
            situations_exclusions = {}  # Key: Character, Value: Situation
        if situations is None:
            situations = set()
        if characters is None:
            characters = set()

        self.situation_exclusions = situations_exclusions
        self.situations = situations
        self.characters = characters
        self.timings = []

    @property
    def prompts(self):
        start_time = time.time()
        # Shuffle in Place
        random.shuffle(self.characters)
        random.shuffle(self.situations)
        shuffled_time = time.time()
        # print(f"Shuffled Time: {shuffled_time-start_time}")
        # Do combinatorics,if this word doesn't scare you, it should
        character_combination_generators = [itertools.combinations_with_replacement(self.characters, x) for x in
                                            range(len(self.characters))]
        situation_combination_generators = [itertools.combinations_with_replacement(self.situations, x) for x in
                                            range(len(self.situations))]
        num_characters = random.randint(1, MAX_CHARACTER_SITUATION_SQUARE_CAPACITY)
        num_situations = random.randint(0, MAX_CHARACTER_SITUATION_SQUARE_CAPACITY)
        print(f"Num Characters:{num_characters} Num Situations:{num_situations}")
        character_combination_generator = itertools.combinations_with_replacement(self.characters, num_characters)
        situation_combination_generator = itertools.combinations_with_replacement(self.situations, num_situations)
        combinations_time = time.time()
        # print(f'Combinations generated in {combinations_time-shuffled_time}')
        cartesian_product = itertools.product(character_combination_generator, situation_combination_generator)
        cartesion_time = time.time()
        # print(f'Computed Cartesian Product in {cartesion_time-combinations_time}')
        setup_time = time.time()
        # print(f'Setup Time:{setup_time-start_time}s')
        for selected_characters, selected_situations in cartesian_product:
            for character in selected_characters:
                if character in self.situation_exclusions:
                    for situation in selected_situations:
                        if situation in self.situation_exclusions[character]:
                            # print(f'Excluding {character} from {situation}')
                            continue
            prompt = Prompt(characters=selected_characters, actions_or_situations=selected_situations)
            yield prompt
