# TODO: Docstring
from functools import wraps

from lib.kaizen.decorators.anneal_types import anneal_types
from lib.kaizen.decorators.track_io import track_io


def kaizenify(func):
    # TODO: Docstring
    # Decorators are applied bottom to top.

    @track_io  # Third, we track the types of inputs and outputs.
    @anneal_types  # Second, we validate and anneal the types.
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper
