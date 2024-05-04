import itertools
import string

from lib.tools.cli import dprint
from lib.tools.uncategorized import letter_generator


class NDimensionalCoordinates:
    def __init__(self, *args, **kwargs):
        if args:
            if isinstance(args[0], dict):
                kwargs.update(args[0])
            elif isinstance(args[0], list):
                # dprint('Assuming first dimension is x_coordinate')
                pass
            else:
                dprint(f"Args {args} are ambiguous, appending to the end of the dimension space")

        self.alphabet = string.ascii_lowercase
        self.data = kwargs
        highest_letter = self.alphabet[self.find_highest_dimension()]
        for i, letter in enumerate(letter_generator(highest_letter)):
            if i >= len(args):
                break
            self.data[letter] = args[i]

    def find_highest_dimension(self):
        dimension_registry = [string.ascii_lowercase.index(x) for x in self.data]
        if not dimension_registry:
            # dprint('Assuming first dimension is x_coordinate')
            return 0  #X
        return max(dimension_registry)

    def __repr__(self):
        return str(self)

    def __str__(self):
        return str(self.data)

    @property
    def rgb(self):
        return self[-3:]

    def __getitem__(self, key):
        if isinstance(key, slice):
            # Normalize slice indices to handle None and potential negative indices
            sorted_keys = sorted(self.data.keys())
            num_keys = len(sorted_keys)

            if 'x' in sorted_keys:
                x_index = sorted_keys.index('x')
                sorted_keys = sorted_keys[x_index:] + sorted_keys[:x_index]

            start, stop, step = key.indices(num_keys)  # Convert slice to absolute indices with wrap-around protection

            # Calculate how many total elements to take, accounting for step
            count = max(0, (stop - start + (step - 1)) // step if step > 0 else (stop - start + (step + 1)) // step)

            # Use itertools.cycle to handle potential wrap-around slices
            cycle_keys = list(itertools.islice(itertools.cycle(sorted_keys), start, start + count * step, step))
            return tuple([self[x] for x in cycle_keys])

        elif isinstance(key, str):
            return self.data.get(key, 0)

        else:
            raise TypeError("Index must be a slice or string representing a dimension.")

    def __add__(self, other):
        if isinstance(other, self.__class__):
            # create a new empty NDimensionalCoordinates for storing result
            result = NDimensionalCoordinates()

            # Use set union to get all dimension letters
            all_dimensions = set(self.data.keys()).union(set(other.data.keys()))

            for d in all_dimensions:
                sumval = self.data.get(d, 0) + other.data.get(d, 0)  # Adds values from both dictionaries
                result.data[d] = sumval

            return result
        else:
            raise TypeError(f"Unsupported operand type for +: 'NDimensionalCoordinates' and '{type(other).__name__}'")

    def __sub__(self, other):
        if isinstance(other, self.__class__):
            # create a new empty NDimensionalCoordinates for storing result
            result = NDimensionalCoordinates()

            # Use set union to get all dimension letters
            all_dimensions = set(self.data.keys()).union(set(other.data.keys()))

            for d in all_dimensions:
                diffval = self.data.get(d, 0) - other.data.get(d, 0)  # Subtract values from both dictionaries
                result.data[d] = diffval

            return result
        else:
            raise TypeError(f"Unsupported operand type for -: 'NDimensionalCoordinates' and '{type(other).__name__}'")

    def __mul__(self, other):
        raise NotImplementedError('Multiplication will be supported later')

    def __truediv__(self, other):
        raise NotImplementedError('Division will be supported later')
