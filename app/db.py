from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#Import the SQLAlchemy library

DATABASE_URL = "postgresql://postgres:postgres@db:5432/telemetry"
#This line defines a database connection string that tells the application how to connect to a PostgreSQL database, including the database type, username, password, host, port, and database name.
engine = create_engine(DATABASE_URL)
#This line creates a database connection engine using the DATABASE_URL, allowing the Python application to connect to and communicate with the database.
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()
#这个 Base 类本身提供了一些属性和方法