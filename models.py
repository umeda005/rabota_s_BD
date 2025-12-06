#ЭТОТ ФАЙЛ КОНКРЕТНО ОПИСЫВАЕТ КАЖДУЮ ТАБЛИЦУ В БД

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True) #ИНДЕКС нужен для поиска
    name = Column(String, index=True)
    age = Column(Integer)

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True) #ИНДЕКС нужен для поиска
    title = Column(String, index=True)
    body = Column(String)
    author_id = Column(Integer, ForeignKey("users.id"))
#В ЭТОМ ПОЛЕ БУДЕМ ПОЛНОСТЬЮ ОПИСЫВАТЬ ИНФУ О ЮЗЕРЕ
    author = relationship("User")
