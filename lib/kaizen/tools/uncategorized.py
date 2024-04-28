import re

from lib.tools.cli import dprint
from lib.tools.exceptions import AnnotationError


def get_docstring_parameter_types(docstring):
    """
    This function looks for docstring annotations following the Sphinx format, e.g. ":param int example: description"
    It returns a list of dictionaries that includes parameter names and their types

    :param docstring: The docstring to parse
    :return: List of dictionaries containing "type" and "var" keys
    """
    if not docstring:
        return []

    sphinx_docstring_pattern = re.compile(r":param\s+(?P<type>[^\s]+)\s+(?P<var>[^\s]+):")
    return [
        {
            "type": match.group('type'),
            "var": match.group('var')
        }
        for match in re.finditer(sphinx_docstring_pattern, docstring)
    ]


def check_annotation(docstring_parameter_information, annotation):
    """
    Check if the type in docstring matches with the function annotation
    If not, raise an AnnotationError
    """
    if docstring_parameter_information and docstring_parameter_information["type"] != annotation.__name__:
        raise AnnotationError(docstring_parameter_information["type"], annotation.__name__, docstring_parameter_information["var"])


def cast_argument(argument, annotation):
    """
    Cast an argument to its annotated type
    If there's a ValueError, catch it and return the error string instead
    """
    try:
        dprint("Casting argument:", argument, "To:", annotation.__name__)
        if argument is None:
            return annotation()
        else:
            # I prefer the explicit else
            return annotation(argument)
    except Exception as e:
        dprint(e)
        return e
