from sqlalchemy import Table, Column, String, MetaData

class IOTypesTable:
    def __init__(self, metadata):
        io_types_table = Table('io_types', metadata,
                               Column('func_name', String),
                               Column('param_name', String),
                               Column('input_type', String),
                               Column('output_type', String),
                               extend_existing=True
                               )
        metadata.create_all()
        self.table = io_types_table