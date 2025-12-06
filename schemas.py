from pydantic import BaseModel


#Данный класс описывает основную структуру любого пользователя
#Является ОСНОВНЫМ КЛАССОМ
class UserBase(BaseModel):
    name: str
    age: int

class UserCreate(UserBase):
    pass


#Здесь наследуем не от класса BaseModel , а от UserBase (он наследует имя и возраст)
class User(UserBase):
    id: int

#Включаем ОРМ- режим , он позволит пайдантик работать с ОРМ - объектами
    #Это нужно , чтоб в БД все корректно отображалось
    class Config:
         orm_mode = True


#Является ОСНОВНЫМ КЛАССОМ
class PostBase(BaseModel):
    title: str
    body: str
    author_id: int


class PostCreate(PostBase):
  pass


class PostResponce(PostBase):
    id: int
    author: User

    class Config:
        orm_mode = True