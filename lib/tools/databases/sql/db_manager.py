from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.orm import sessionmaker


class DBManager:
    def __init__(self, db_name, path='tmp'):
        path = '/'.join([path, db_name])
        database_uri = f'sqlite:///{path}'
        # dprint("database_uri:", database_uri)
        self.engine = create_engine(database_uri)
        self.metadata = MetaData()
        self.metadata.bind = self.engine
        session = sessionmaker(bind=self.engine)
        self.session = session()

    def get_table(self, table_name):
        return Table(table_name, self.metadata)

    def insert_data(self, table, data):
        query = table.insert().values(data)
        self.session.execute(query)

    def insert_bulk_data(self, data):
        self.session.bulk_save_objects(data)

    def commit(self):
        self.session.commit()

    def close(self):
        self.session.close()
