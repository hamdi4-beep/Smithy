from sqlalchemy import Table, Column, Float, Integer, MetaData


class PositionsTable:
    def __init__(self, db_manager):
        self.metadata = MetaData()
        self.table = Table('positions', self.metadata,
                           Column('x', Float),
                           Column('y', Float),
                           Column('z', Float),
                           Column('r', Integer),
                           Column('g', Integer),
                           Column('b', Integer),
                           extend_existing=True
                           )
        self.metadata.create_all(bind=db_manager.engine)  # Ensure you pass the SQLAlchemy engine instance here
