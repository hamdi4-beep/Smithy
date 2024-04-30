import string

from lib.tools.cli import dprint
from lib.tools.uncategorized import letter_generator


class NDimensionalCoordinates:
    def __init__(self, *args, **kwargs):
        if args:
            if isinstance(args[0], dict):
                kwargs.update(args[0])
            elif isinstance(args[0], list):
                dprint('Assuming first dimension is x_coordinate')
            else:
                dprint(f"Args {args} are ambiguous, appending to the end of the dimension space")

        self.alphabet = string.ascii_lowercase
        self.data = kwargs
        highest_letter = self.alphabet[self.find_highest_dimension()]
        for i, letter in enumerate(letter_generator(highest_letter)):
            self.data[letter] = args[i]

    def find_highest_dimension(self):
        dimension_registry = [string.ascii_lowercase.index(x) for x in self.data]
        return max(dimension_registry)
