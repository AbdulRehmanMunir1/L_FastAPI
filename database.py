from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Replace with your actual MySQL credentials and database name
DATABASE_URL = "mysql+pymysql://root:rehman123@localhost:3306/fastapi_db"

engine = create_engine(DATABASE_URL, echo=True)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)


