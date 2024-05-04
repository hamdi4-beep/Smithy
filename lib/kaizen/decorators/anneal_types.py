# TODO: Make a docstring

import ast
import inspect
import textwrap
from functools import wraps

from lib.kaizen.tools.uncategorized import get_docstring_parameter_types, check_annotation, cast_argument
from lib.tools.cli import dprint
from lib.tools.exceptions import CastErrorReport, ParameterValidationError
from lib.tools.file_tools.files import quickwrite
from lib.tools.uncategorized import dictionary_in_list_matching_value


def anneal_types(func):
    """
    A decorator function that checks the function argument types against both specified function
    annotations and types given in the docstring. If annotations exist, it tries to cast arguments
    to these types. In case of exceptions, it raises a ParameterValidationError with a cast error report.

    :param func: function to be checked and wrapped
    :type func: Any Callable (function/method)
    :return: Wrapper function with type checking and casting logic
    :rtype: Callable

    **Example**::

        >>> @anneal_types
        ... def add_numbers(a: int, b: int):
        ...     '''Adds two numbers
        ...
        ...     :param a: first number
        ...     :type a: int
        ...     :param b: second number
        ...     :type b: int
        ...     :return: sum of a and b
        ...     :rtype: int
        ...     '''
        ...     return a + b
        ...
        >>> print(add_numbers("1", "2"))
        3
    """
    # Get the function's signature (parameters and their types)
    signature = inspect.signature(func)

    # Grab the source code of the function and its docstring using ast module
    source = inspect.getsource(func)
    source = textwrap.dedent(source)
    abstract_syntax_tree = ast.parse(source)
    docstring = ast.get_docstring(abstract_syntax_tree)

    @wraps(func)
    def wrapper(*args, **kwargs):
        """
        Wrapper function that handles the type checking and casting.

        - Gathers parameter types from the function's docstring
        - Binds arguments to the function's signature
        - Checks if the argument type matches the function annotation
        - Applies casting as per the annotation and logs exceptions if casting fails
        - Raises a custom exception, ParameterValidationError, in case of any cast errors
        """
        cast_errors = {}  # Store errors encountered during argument casting
        docstring_parameter_types = get_docstring_parameter_types(
            docstring)  # Get parameter types specified in docstring

        bound_args = signature.bind(*args, **kwargs)

        for name, value in bound_args.arguments.items():
            annotation = signature.parameters[name].annotation  # Get the annotation type of parameter
            # Finds the dictionary from docstring_parameter_types list which contains the 'name' as its value
            docstring_parameter_information = next(dictionary_in_list_matching_value(name, docstring_parameter_types),
                                                   None)
            # Function to check if the type in docstring matches with the function annotation
            check_annotation(docstring_parameter_information, annotation)
            fully_qualified_name = f'{func.__qualname__}.{name}'
            # dprint(f"Checking annotation for {fully_qualified_name}")
            if annotation is not inspect.Parameter.empty:  # If type annotation exists
                # Try to cast the argument to its annotated type
                result = cast_argument(value, annotation)
                # dprint(f"Cast result: {result}")
                if isinstance(result, Exception):  # If casting raises exception store it
                    cast_errors[fully_qualified_name] = result
                else:
                    bound_args.arguments[name] = result  # Casted value

        if cast_errors:  # If any errors were encountered
            dprint(f"Cast Errors: {cast_errors}")
            cast_error_report = CastErrorReport(cast_errors)
            # dprint(cast_error_report)
            quickwrite(cast_error_report.report, 'error_report.json')
            raise ParameterValidationError(str(cast_error_report))  # Raise a custom error with the cast error report

        # Call the function with possibly-casted values
        return func(*bound_args.args,
                    **bound_args.kwargs)  # If no errors were encountered, invoke the original function

    return wrapper
