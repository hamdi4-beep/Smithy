import inspect
from functools import wraps

from lib.kaizen.tables.io_types import IOTypesTable
from lib.tools.databases.sql.manager import DBManager

# Get a db manager instance
db_manager = DBManager('io_types.db')
# Create a table instance with the metadata from db manager
io_types_table = IOTypesTable(db_manager.metadata)


def track_io(func):
    # This function marks the inner function to be tracked wrt input/output types
    @wraps(func)
    def wrapper(*args, **kwargs):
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
