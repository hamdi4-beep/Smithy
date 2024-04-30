import traceback
from collections import defaultdict, Counter


class InvalidParameterCombinationException(Exception):
    """Exception raised when the combination of parameters is invalid."""

    def __init__(self, message="Invalid combination of parameters"):
        self.message = message
        super().__init__(self.message)


class ParameterValidationError(Exception):
    """
    This is a custom Error class to handle parameter validation errors in a function.
    """


class CastErrorReport:

    def __init__(self, exceptions):
        self.exceptions = exceptions
        self.report = self.generate_report()
        self.total_errors = len(exceptions)
        self.error_types_count = len(self.report)
        self.most_common = self.get_most_common_error()

    def generate_report(self):
        report = defaultdict(list)
        print(f"Exceptions:{list(self.exceptions.values())}")
        for fully_qualified_name, exception in self.exceptions.items():
            trace_list = traceback.extract_tb(exception.__traceback__)
            traceback_details = []
            for trace in trace_list:
                file = trace.filename
                line_no = trace.lineno
                function_name = trace.name
                context = trace.line
                # Capture debugging information
                traceback_details.append({
                    'file': file,
                    'line': line_no,
                    'function': function_name,
                    'context': context
                })

            # Add to report
            report[type(exception).__name__].append({
                'type': type(exception).__name__,
                'message': str(exception),
                'traceback_details': traceback_details
            })

        return dict(report)

    def get_most_common_error(self):
        types = [type(ex).__name__ for ex in self.exceptions]
        most_common = Counter(types).most_common(1)[0]
        return {most_common[0]: most_common[1]}  # error: count

    def __str__(self):
        returned_str = f"Total Errors: {self.total_errors}, " \
                       f"Error Types: {self.error_types_count}, " \
                       f"Most Common: {self.most_common}\n\n"
        for ex_type, infos in self.report.items():
            returned_str += f'Error: {ex_type}, Occurrences: {len(infos)}\n'
            for i, info in enumerate(infos):
                returned_str += f'Error {i + 1} Details:\n'
                for k, v in info.items():
                    if k == "traceback_details":
                        for trace in v:
                            returned_str += f'  Traceback:\n'
                            for key, val in trace.items():
                                returned_str += f'    {key} : {val}\n'
                    else:
                        returned_str += f'  {k} : {v}\n'

        return returned_str


class AnnotationError(Exception):
    """
    There is an issue with your annotated types
    """

    def __init__(self, docstring_type, annotated_type, parameter):
        super().__init__(
            f"Conflict in doctring type <{docstring_type}> and annotated type <{annotated_type}> for parameter '{parameter}'")
