import itertools
import string

import numpy as np

from lib.tools.cli import dprint


class Derek:
    """
    Derek: A position in Nyllabus space

    Derek is no more obtuse than "tensor"
    But it's BETTER

    Because a Derek exists in Memory

    In real physical space

    Yes, electrons are real physical things

    No, you can't ignore them

    Yes, I know you really want to

    OH NO, POINTS AREN'T INFINITELY SMALL ANYMORE!
    WHAT WILL I DO??? Cries the mathemetician

    I feel no pity.

    If you're going to make up words, make
    them easy.
    """

    def __init__(self, *args, global_axis_boundary=None, **kwargs):
        self.data = {}
        if global_axis_boundary is None:
            self.global_axis_boundary = 2048
        else:
            self.global_axis_boundary = global_axis_boundary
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
                        self.data[chr(ord('x') + i)] = value % self.global_axis_boundary
                except TypeError as e:
                    raise e
                    # If it's not iterable, handle the argument according to your logic
                    dprint(f"Argument {args[0]} is not iterable. Handling it according to custom logic.")
        elif args:
            # Handle multiple arguments by treating them as values for sequential dimensions
            # Assign each value to a sequentially named dimension using chr(ord('x') + i)
            for i, value in enumerate(args):
                self.data[chr(ord('x') + i)] = value % global_axis_boundary

        # Update with keyword arguments if any
        self.data.update(kwargs)

    def to_numpy(self):
        """
        Convert the Derek data to a NumPy array.
        Assumes the dimensions are ordered alphabetically.
        """
        # Extract the values ordered by dimension keys sorted alphabetically
        ordered_keys = sorted(self.data.keys())
        values = [np.int64(self.data[key] % self.global_axis_boundary) for key in ordered_keys]
        return np.array(values)

    @classmethod
    def from_numpy(cls, array, dimension_names=None):
        """
        Create Derek from a NumPy array with optionally specified dimension names.
        Autofills missing dimension names alphabetically starting from the last provided name or 'x' if none are provided.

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
            return 0  # X
        return max(dimension_registry)

    def __repr__(self):
        return str(self)

    def __str__(self):
        return str(self.data)

    @property
    def rgb(self):
        # Calculate the absolute values of each component of the position
        abs_x = abs(self[-3])
        abs_y = abs(self[-2])
        abs_z = abs(self[-1])

        # Use modulo to ensure each value is between 0 and 255
        r = int(abs_x) % 256
        g = int(abs_y) % 256
        b = int(abs_z) % 256

        return r, g, b

    @rgb.setter
    def rgb(self, new_rgb):
        """
        Setter for the rgb property.
        """
        if len(new_rgb) != 3:
            raise ValueError("RGB value must be a tuple of length 3")

        # Get the three highest letters alphabetically
        sorted_keys = sorted(self.data.keys())
        rgb_keys = sorted_keys[-3:]

        # Update RGB values in the self.data dictionary
        for key, value in zip(rgb_keys, new_rgb):
            self.data[key] = value

    def accelerate_rgb(self, acceleration):
        """
        Update the RGB values based on acceleration.
        """
        current_rgb = self.rgb
        new_rgb = tuple(int(current_rgb[i] + acceleration[i]) for i in range(3))
        self.rgb = new_rgb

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
        elif isinstance(key, int):
            ordered_keys = sorted(self.data.keys())
            data_key = ordered_keys[key]
            return self.data[data_key]
        else:
            raise TypeError("Index must be a slice or string representing a dimension.")

    def __add__(self, other):
        if isinstance(other, self.__class__):
            # create a new empty Derek for storing result
            result = Derek()

            # Use set union to get all dimension letters
            all_dimensions = set(self.data.keys()).union(set(other.data.keys()))

            for d in all_dimensions:
                sumval = self.data.get(d, 0) + other.data.get(d, 0)  # Adds values from both dictionaries
                result.data[d] = sumval

            return result
        elif isinstance(other, np.ndarray):
            dimension_names = list(self.data.keys())
            dimension_values = self.to_numpy() + other
            result = Derek.from_numpy(dimension_values, dimension_names)
            return result
        else:
            raise TypeError(f"Unsupported operand type for +: 'Derek' and '{type(other).__name__}'")

    def __sub__(self, other):
        if isinstance(other, self.__class__):
            # create a new empty Derek for storing result
            result = Derek()

            # Use set union to get all dimension letters
            all_dimensions = set(self.data.keys()).union(set(other.data.keys()))

            for d in all_dimensions:
                diffval = self.data.get(d, 0) - other.data.get(d, 0)  # Subtract values from both dictionaries
                result.data[d] = diffval

            return result
        elif isinstance(other, np.ndarray):
            dimension_names = list(self.data.keys())
            dimension_values = self.to_numpy() - other
            result = Derek.from_numpy(dimension_values, dimension_names)
            return result
        else:
            raise TypeError(f"Unsupported operand type for -: 'Derek' and '{type(other).__name__}'")

    def __mul__(self, other):
        # print('Derek:',self, 'Other:',other)
        if isinstance(other, (int, float)):  # Handle scalar multiplication
            # Return a new instance where each dimension is scaled by the scalar value
            dimensions = {}
            for key, value in self.data.items():
                try:
                    dimensions[key] = value * other
                except RuntimeWarning:
                    projected = self._predict_overflow(value, other)
                    dimensions[key] = projected

            return Derek(**dimensions)

        elif isinstance(other, Derek):  # Handle vector operations
            # Dot product
            dot_product = sum(self[k] * other[k] for k in self.data if k in other.data)

            # Canonical product
            canonical_product = Derek({k: self[k] * other[k] for k in self.data if k in other.data})

            # Wedge product
            try:
                wedge_product = self.wedge_product(other)
            except ValueError:
                wedge_product = Derek()

            # Instead of returning a new Derek, return a tuple of the three results
            return dot_product, wedge_product, canonical_product
        else:
            raise TypeError(f"Unsupported operand type for *: 'Derek' and '{type(other).__name__}'")

    def dot_product(self, other):
        if not isinstance(other, Derek):
            raise TypeError("Operand must be Derek")
        return sum(self[k] * other[k] for k in self.data if k in other.data)

    # noinspection PyUnreachableCode
    def wedge_product(self, other):
        """
        Calculate the wedge product of two NDimensionalCoordinates objects.
        Only supports 3D vectors.

        Parameters:
            other (NDimensionalCoordinates): The other vector for the wedge product operation.

        Returns:
            NDimensionalCoordinates: The result of the wedge product operation.
        """
        # Find the intersection of keys between self.data and other.data dictionaries
        self_keys = set(self.data.keys())
        other_keys = set(other.data.keys())
        common_keys = self_keys.intersection(other_keys)

        # Ensure both vectors are 3D
        if len(common_keys) % 3 != 0:
            raise ValueError("Both operands must have dimensions divisible by 3")

        # Extract components of both vectors
        u = np.array([self[k] for k in common_keys])
        v = np.array([other[k] for k in common_keys])

        # Calculate the cross product
        wedge_product = np.cross(u, v)

        # Create an NDimensionalCoordinates object from the result
        result = Derek.from_numpy(wedge_product, dimension_names=list(common_keys))

        return result

    def canonical_product(self, other):
        if not isinstance(other, Derek):
            raise TypeError("Operand must be Derek")
        return Derek({k: self[k] * other[k] for k in self.data if k in other.data})

    def __truediv__(self, other):
        if isinstance(other, (int, float)):  # Scalar division
            return Derek({k: v / other for k, v in self.data.items()})
        elif isinstance(other, Derek):  # Canonical division
            return Derek({k: self.data.get(k, 0) / other.data.get(k, 1) for k in self.data})
        else:
            raise TypeError(f"Unsupported operand type for /: 'Derek' and '{type(other).__name__}'")

    def _predict_overflow(self, value, multiplier):
        max_float = np.finfo(np.float64).max
        min_float = np.finfo(np.float64).min

        # Checking if the product might overflow without performing it directly
        if multiplier == 0:
            return 0.0
        if abs(value) > max_float / abs(multiplier):
            # Result would overflow
            return max_float if value * multiplier > 0 else min_float
        if abs(value) < min_float / abs(multiplier):
            # Result would underflow
            return 0.0

        # Safe to perform the multiplication
        return value * multiplier
