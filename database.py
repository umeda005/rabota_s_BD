from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQL_DB_URL = 'sqlite:///./db.sqlite3'

#SQLITE имеет ограничения на подключения из различных потоков , поэтому при
#помощи следующего кода мы отключаем это ограничение)
engine = create_engine(SQL_DB_URL, connect_args={'check_same_thread': False})

session_local = sessionmaker(autocommit=False, bind=engine)

Base = declarative_base()