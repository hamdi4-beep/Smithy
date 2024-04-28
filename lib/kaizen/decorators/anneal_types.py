# TODO: Make a docstring

import ast
import inspect
import textwrap
from functools import wraps

from lib.kaizen.tools.uncategorized import get_docstring_parameter_types, check_annotation, cast_argument
from lib.tools.cli import dprint
from lib.tools.exceptions import CastErrorReport, ParameterValidationError
from lib.tools.files import quickwrite
from lib.tools.uncategorized import dictionary_in_list_matching_value


def anneal_types(func):
    # TODO: Docstring
    # Get the function's signature
    signature = inspect.signature(func)
    # Retrieve function docstring
    source = inspect.getsource(func)
    source = textwrap.dedent(source)
    abstract_syntax_tree = ast.parse(source)
    docstring = ast.get_docstring(abstract_syntax_tree)

    @wraps(func)
    def wrapper(*args, **kwargs):
        # TODO: Docstring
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
            dprint(cast_error_report)
            quickwrite(cast_error_report.report)
            raise ParameterValidationError(str(cast_error_report))

        return func(*bound_args.args, **bound_args.kwargs)  # Call the function with possibly-casted values

    return wrapper
