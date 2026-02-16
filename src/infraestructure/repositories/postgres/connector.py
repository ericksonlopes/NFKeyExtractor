from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from src.config.settings import settings

engine = create_engine(settings.database_url)

Session = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base = declarative_base()


class ConnectorPostgres:
    def __init__(self):
        self.session = Session()

    def __enter__(self):
        return self.session

    def __exit__(self, *args, **kwargs):
        self.session.close()
