from lib.kaizen.decorators.anneal_types import anneal_types
from lib.kaizen.decorators.track_io import track_io


def kaizenify(func):
    # Decorators are applied bottom to top.
    @track_io  # Second, we track the types of inputs and outputs.
    @anneal_types  # First, we validate and anneal the types.
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper
