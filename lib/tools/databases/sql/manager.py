from sqlalchemy import create_engine, Column, String, Table, MetaData
from sqlalchemy.orm import sessionmaker


from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker


class DBManager:
    def __init__(self, db_name, path='tmp'):
        path = '/'.join([path, db_name])
        self.engine = create_engine(f'sqlite:///{path}')
        self.metadata = MetaData()
        self.metadata.bind = self.engine
        session = sessionmaker(bind=self.engine)
        self.session = session()

    def insert_data(self, table, data):
        query = table.insert().values(data)
        self.session.execute(query)

    def commit(self):
        self.session.commit()

    def close(self):
        self.session.close()