from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

username = 'root'
password = 'password'
host = 'localhost'
port = 3306
database_name = 'database_name'

# Construct the database URL
db_url = f"mysql+mysqlconnector://{username}:{password}@{host}:{port}/{database_name}"

engine= create_engine(db_url)
session= sessionmaker(autocommit= False, autoflush= False, bind= engine)