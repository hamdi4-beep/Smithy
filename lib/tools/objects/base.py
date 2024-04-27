import abc


# noinspection PyMethodParameters
class AbstractChaosObject(abc.ABC):

    @abc.abstractmethod
    def from_dict(cls, value):
        """This classmethod is supposed to take a dictionary 'value' and return an instance of the class."""
        pass

    @abc.abstractmethod
    def from_list(cls, value):
        """This classmethod is supposed to take a list 'value' and return an instance of the class."""
        pass

    @abc.abstractmethod
    def from_str(cls, value):
        """This classmethod is supposed to take a str 'value' and return an instance of the class."""
        pass

    @abc.abstractmethod
    def from_tuple(cls, value):
        """This classmethod is supposed to take a tuple 'value' and return an instance of the class."""
        pass

    @abc.abstractmethod
    def from_set(cls, value):
        """This classmethod is supposed to take a set 'value' and return an instance of the class."""
        pass

    @abc.abstractmethod
    def from_int(cls, value):
        """This classmethod is supposed to take an int 'value' and return an instance of the class."""
        pass

    @abc.abstractmethod
    def from_float(cls, value):
        """This classmethod is supposed to take a float 'value' and return an instance of the class."""
        pass

    @abc.abstractmethod
    def from_complex(cls, value):
        """This classmethod is supposed to take a complex 'value' and return an instance of the class."""
        pass

    @abc.abstractmethod
    def from_bytes(cls, value):
        """This classmethod is supposed to take bytes 'value' and return an instance of the class."""
        pass


class ChaosObject(AbstractChaosObject):

    def __init__(self, value=None):
        self.value = value

    @classmethod
    def from_dict(cls, value):
        """This classmethod takes a dictionary 'value' and returns an instance of ChaosObject with the dict as its attribute."""
        return cls(value)

    @classmethod
    def from_list(cls, value):
        """This classmethod takes a list 'value' and returns an instance of ChaosObject with the list as its attribute."""
        return cls(value)

    @classmethod
    def from_str(cls, value):
        """This classmethod takes a string 'value' and returns an instance of ChaosObject with the string as its attribute."""
        return cls(value)

    @classmethod
    def from_tuple(cls, value):
        """This classmethod takes a tuple 'value' and returns an instance of ChaosObject with the tuple as its attribute."""
        return cls(value)

    @classmethod
    def from_set(cls, value):
        """This classmethod takes a set 'value' and returns an instance of ChaosObject with the set as its attribute."""
        return cls(value)

    @classmethod
    def from_int(cls, value):
        """This classmethod takes an integer 'value' and returns an instance of ChaosObject with the integer as its attribute."""
        return cls(value)

    @classmethod
    def from_float(cls, value):
        """This classmethod takes a float 'value' and returns an instance of ChaosObject with the float as its attribute."""
        return cls(value)

    @classmethod
    def from_complex(cls, value):
        """This classmethod takes a complex number 'value' and returns an instance of ChaosObject with the complex number as its attribute."""
        return cls(value)

    @classmethod
    def from_bytes(cls, value):
        """This classmethod takes bytes 'value' and returns an instance of ChaosObject with the bytes as its attribute."""
        return cls(value)
