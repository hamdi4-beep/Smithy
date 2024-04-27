from sqlalchemy import Table, Column, String, MetaData


class IOTypesTable:
    def __init__(self, db_manager):
        self.metadata = MetaData()
        self.table = Table('io_types', self.metadata,
                           Column('func_name', String),
                           Column('param_name', String),
                           Column('input_type', String),
                           Column('output_type', String),
                           extend_existing=True
                           )
        self.metadata.create_all(bind=db_manager.engine)  # pass engine instance here
