import itertools
import string

import numpy as np

from lib.tools.cli import dprint


class NDimensionalCoordinates:
    def __init__(self, *args, **kwargs):
        self.data = {}

        # Process the first positional argument if it's the only one and specially formatted
        if len(args) == 1:
            if isinstance(args[0], dict):
                self.data.update(args[0])  # Assume it's a dictionary with named dimensions
            else:
                try:
                    # Try to iterate over the first argument assumed to be an iterable (like a list or tuple)
                    iterable = iter(args[0])
                    for i, value in enumerate(iterable):
                        # Convert integer to corresponding character starting from 'x' for dimension names
                        # chr(ord('x') + i) translates index 0,1,2,... to 'x','y','z',...
                        self.data[chr(ord('x') + i)] = value
                except TypeError:
                    # If it's not iterable, handle the argument according to your logic
                    dprint(f"Argument {args[0]} is not iterable. Handling it according to custom logic.")
        elif args:
            # Handle multiple arguments by treating them as values for sequential dimensions
            # Assign each value to a sequentially named dimension using chr(ord('x') + i)
            for i, value in enumerate(args):
                self.data[chr(ord('x') + i)] = value

        # Update with keyword arguments if any
        self.data.update(kwargs)

    def to_numpy(self):
        """
        Convert the NDimensionalCoordinates data to a NumPy array.
        Assumes the dimensions are ordered alphabetically.
        """
        # Extract the values ordered by dimension keys sorted alphabetically
        ordered_keys = sorted(self.data.keys())
        values = [self.data[key] for key in ordered_keys]
        return np.array(values)

    @classmethod
    def from_numpy(cls, array, dimension_names=None):
        """
        Create NDimensionalCoordinates from a NumPy array with optionally specified dimension names.
        Auto-fills missing dimension names alphabetically starting from the last provided name or 'x' if none are provided.

        Parameters:
        array (np.ndarray): The NumPy array to convert.
        dimension_names (list of str, optional): The names of the dimensions corresponding to the array elements.
        """
        if dimension_names is None:
            # Start dimension names from 'x' if none are provided
            dimension_names = [chr(ord('x') + i) for i in range(len(array))]
        else:
            # Calculate missing dimension count
            missing_count = len(array) - len(dimension_names)
            if missing_count > 0:
                # Start filling dimension names from the last provided name's successor
                last_provided = dimension_names[-1]
                start_index = string.ascii_lowercase.index(last_provided[-1]) + 1
                additional_names = [chr(start_index + i) for i in range(missing_count)]
                dimension_names += additional_names

        # Create a dictionary from the dimension names and array elements
        data = dict(zip(dimension_names, array))
        return cls(data)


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
    if isinstance(other, (int, float)):  # Handle scalar multiplication
        # Return a new instance where each dimension is scaled by the scalar value
        return NDimensionalCoordinates({k: v * other for k, v in self.data.items()})
    elif isinstance(other, NDimensionalCoordinates):  # Handle vector operations
        # Dot product
        dot_product = sum(self[k] * other[k] for k in self.data if k in other.data)

        # Canonical product
        canonical_product = NDimensionalCoordinates({k: self[k] * other[k] for k in self.data if k in other.data})

        # Wedge product
        # Find the intersection of keys between self.data and other.data dictionaries
        self_keys = set(self.data.keys())
        other_keys = set(other.data.keys())
        common_keys = self_keys.intersection(other_keys)

        # Check if all keys from self.data are present in other.data
        if common_keys:
            # If common keys exist, proceed with the wedge product operation using the intersection of keys
            keys = list(common_keys)
            if len(keys) == len(self.data) == len(other.data) == 3:
                # If the number of common keys is 3 and each object has exactly 3 dimensions, perform the wedge product operation for 3D vectors
                u = [self[k] for k in keys]
                v = [other[k] for k in keys]
                wedge_product = np.cross(u, v)
                wedge_product = NDimensionalCoordinates(dict(zip(keys, wedge_product)))
            else:
                # If the number of common keys is not 3 or the dimensions don't match, handle the operation accordingly
                wedge_product = NDimensionalCoordinates()  # Return empty if not 3D
        else:
            # If there are no common keys between self.data and other.data, skip the wedge product operation
            wedge_product = NDimensionalCoordinates()

        # Instead of returning a new NDimensionalCoordinates, return a tuple of the three results
        return (dot_product, wedge_product, canonical_product)
    else:
        raise TypeError(f"Unsupported operand type for *: 'NDimensionalCoordinates' and '{type(other).__name__}'")

    def __repr__(self):
        return str(self.data)

    def dot_product(self, other):
        if not isinstance(other, NDimensionalCoordinates):
            raise TypeError("Operand must be NDimensionalCoordinates")
        return sum(self[k] * other[k] for k in self.data if k in other.data)

    def wedge_product(self, other):
        # Calculating for 3D vectors only
        keys = ['x', 'y', 'z']
        if all(k in self.data and k in other.data for k in keys):
            a = np.array([self[k] for k in keys])
            b = np.array([other[k] for k in keys])
            result = np.cross(a, b)
            return NDimensionalCoordinates(dict(zip(keys, result)))
        else:
            raise ValueError("Both operands must have 'x', 'y', and 'z' coordinates")

    def canonical_product(self, other):
        if not isinstance(other, NDimensionalCoordinates):
            raise TypeError("Operand must be NDimensionalCoordinates")
        return NDimensionalCoordinates({k: self[k] * other[k] for k in self.data if k in other.data})

    def __truediv__(self, other):
        if isinstance(other, (int, float)):  # Scalar division
            return NDimensionalCoordinates({k: v / other for k, v in self.data.items()})
        elif isinstance(other, NDimensionalCoordinates):  # Canonical division
            return NDimensionalCoordinates({k: self.data.get(k, 0) / other.data.get(k, 1) for k in self.data})
        else:
            raise TypeError(f"Unsupported operand type for /: 'NDimensionalCoordinates' and '{type(other).__name__}'")
