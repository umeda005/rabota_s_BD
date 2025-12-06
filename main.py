from fastapi import FastAPI, HTTPException, Path, Query, Body, Depends
from typing import Optional, List, Dict , Annotated
from sqlalchemy.orm import Session

from models import User, Base , Post
from database import engine , session_local
from schemas import UserCreate, PostCreate, PostResponce, User as DbUser

#автоматическое создание базы через SQLAlchemy
#То есть , SQLAlchemy сама создаёт файл базы, если его нет
#И таблицы создаются автоматически из классов-моделей ( User) через Base.metadata.create_all(bind=engine)
app = FastAPI()

#Создаем БД на основе моделей , которые у нас есть
Base.metadata.create_all(bind=engine)

def get_db():
    db = session_local()
    try: #Возвращает сессию базы данных для использования в маршрутах
        yield db
    finally:
        db.close()
#Через эту сессию мы пробуем подключиться к БД и независимо от результатов , позже мы закрываем соединение

#Наша страничка будет срабатывать на URL - USERS
@app.post("/users/", response_model=DbUser)
async def create_user(user: UserCreate, db: Session = Depends(get_db)) -> DbUser:
    db_user = User(name=user.name, age=user.age)
    db.add(db_user)
    db.commit() #СОХРАНЕНИЕ
    db.refresh(db_user) #Это нужно чтоб наша БД обновилась , с учетом добавления нового пользователя
    return db_user #ВОЗВРАЩАЕМ СОЗДАННОГО ПОЛЬЗОВАТЕЛЯ

@app.post("/posts/", response_model=PostResponce)
async def create_post(post: PostCreate, db: Session = Depends(get_db)) -> PostResponce:
    db_user = db.query(User).filter(User.id == post.author_id).first()
    if db_user is None:
        return HTTPException(status_code=404, detail="User not found")


    db_post = Post(title=post.title, body=post.body, author_id=post.author_id)
    db.add(db_post)
    db.commit() #СОХРАНЕНИЕ
    db.refresh(db_post) #Это нужно чтоб наша БД обновилась , с учетом добавления нового пользователя

    return db_post

#Функция для возвращения АБСОЛЮТНО ВСЕХ ПОСТОВ
@app.get("/posts/", response_model=List[PostResponce])
async def posts(db: Session = Depends(get_db)) -> List[PostResponce]:
    return db.query(Post).all()