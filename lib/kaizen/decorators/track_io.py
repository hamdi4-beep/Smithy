# TODO: Docstring
import inspect
import os
from functools import wraps

from lib.kaizen.tables.io_types import IOTypesTable
from lib.tools.databases.sql.db_manager import DBManager
from lib.tools.file_tools.files import find_project_root


class IOTableManager:
    # TODO: Docstring
    def __init__(self, ):
        # TODO: Docstring
        project_root = find_project_root()
        db_path = os.path.join(project_root, 'tmp')
        # Get a db manager instance
        self.db_manager = DBManager('kaizen.db', path=db_path)
        # Create a table instance with the metadata from db manager
        self.io_types_table = IOTypesTable(self.db_manager)


def track_io(func, table_manager=IOTableManager):
    # TODO: Docstring
    table_manager = table_manager()
    db_manager = table_manager.db_manager
    io_types_table = table_manager.io_types_table

    # This function marks the inner function to be tracked wrt input/output types
    @wraps(func)
    def wrapper(*args, **kwargs):
        # TODO: Docstring
        # Get function name and signature
        func_name = func.__name__
        signature = inspect.signature(func)
        param_names = list(signature.parameters.keys())

        # Identify types of input parameters
        input_types = [type(arg).__name__ for arg in args] + [type(kwargs[k]).__name__ for k in kwargs]

        # Invoke the function and get the result
        result = func(*args, **kwargs)

        # Check if result is a tuple (multiple return values) or a single value
        # We use a list to handle both cases
        output_types = [type(out).__name__ for out in result] if isinstance(result, tuple) else [type(result).__name__]

        # Insert information into the database.
        # Note: This creates one record per input - output type pair per invocation
        for name, input_type in zip(param_names, input_types):
            for output_type in output_types:
                row = {
                    'func_name': func_name,
                    'param_name': name,
                    'input_type': input_type,
                    'output_type': output_type
                }
                db_manager.insert_data(io_types_table.table, row)

        # Commit the changes to the database
        db_manager.commit()

        return result

    # return the function wrapped with the tracking logic
    return wrapper
