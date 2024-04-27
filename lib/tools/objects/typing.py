import ast
import inspect
import re
from functools import wraps

from lib.tools.exceptions import ParameterValidationError, CastErrorReport
from lib.tools.files import quickwrite


class AnnotationError(Exception):
    """
    There is an issue with your annotated types
    """

    def __init__(self, docstring_type, annotated_type, parameter):
        super().__init__(f"Conflict in doctring type <{docstring_type}> and annotated type <{annotated_type}> for parameter '{parameter}'")

def dictionary_in_list_matching_value(target_value, dictionary_list, item_key='var'):
    """
    Generator

    Yield the first dictionary in dictionary_list list where dictionary_list[item_key] matches target_value.

    target_value : str
        The name of the parameter / variable to match.

    dictionary_list : list of dict
        A list of dictionaries, each containing 'type' and 'var' keys.

    Yields a dictionary from dictionary_list where 'var' matches target_value.
    If no match is found, return None.
    """
    yield next((item for item in dictionary_list if item[item_key] == target_value), None)

def get_docstring_parameter_types(doc):
    """
    This function looks for docstring annotations following the Sphinx format, e.g. ":param int example: description"
    It returns a list of dictionaries that includes parameter names and their types

    :param doc: The docstring to parse
    :return: List of dictionaries containing "type" and "var" keys
    """

    sphinx_docstring_pattern = re.compile(r":param\s+(?P<type>[^\s]+)\s+(?P<var>[^\s]+):")
    return [
        {
            "type": match.group('type'),
            "var": match.group('var')
        }
        for match in re.finditer(sphinx_docstring_pattern, doc)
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
        return annotation(argument)
    except Exception as e:
        return e


def anneal_types(func):
    # Get the function's signature
    signature = inspect.signature(func)
    # Retrieve function docstring
    docstring = ast.get_docstring(ast.parse(inspect.getsource(func)))

    @wraps(func)
    def wrapper(*args, **kwargs):
        # Prepare containers for error reports
        cast_errors = {}

        # Retrieve function parameter types from docstring
        docstring_parameter_types = get_docstring_parameter_types(docstring)

        # Bind arguments to the signature of the function
        # This form of binding helps to map the passed arguments to their correct parameters,
        # even when they're passed in a different order than the function expects.
        # It also aids in handling default values for parameters that were not provided when the function was called.
        bound_args = signature.bind(*args, **kwargs)

        for name, value in bound_args.arguments.items():
            annotation = signature.parameters[name].annotation

            # A dictionary if one of the docstring params
            docstring_parameter_information = next(dictionary_in_list_matching_value(name, docstring_parameter_types), None)

            # Check if the type in docstring matches with the function annotation
            check_annotation(docstring_parameter_information, annotation)

            if annotation is not inspect.Parameter.empty:  # If there's type annotation
                # Try to cast the argument to its annotated type
                result = cast_argument(value, annotation)
                if isinstance(result, Exception):  # Log the exceptions
                    # Add error to report
                    cast_errors[name] = result
                else:
                    bound_args.arguments[name] = result  # Otherwise, the cast succeeded

        # If there were casting errors, raise an exception with the report
        if cast_errors:
            cast_error_report = CastErrorReport(cast_errors)
            quickwrite(cast_error_report.report)
            raise ParameterValidationError(str(cast_error_report))

        return func(*bound_args.args, **bound_args.kwargs)  # Call the function with possibly-casted values

    return wrapper
