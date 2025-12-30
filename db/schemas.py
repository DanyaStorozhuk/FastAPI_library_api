# Тут знаходяться класи, які будуть представляти собою Pydantic моделі

from typing import Union, List
from pydantic import BaseModel, Field


# Модель для створення нової книги (вхід)
class BookClient(BaseModel):
    title: str = Field(min_length = 1, max_length = 100, description = "Назва книги")
    pages: int = Field(default = None, gt = 10, description = "Кількість сторінок (мінімум 10)")


# Модель для повернення книги з БД (вихід - при поверненні з API ми вже знаємо id та автора книги)
class BookDB(BookClient):
    id: int
    author_id: int
    # конфігурація, яка вказує що ми хочемо зробити Pydantic модель сумісною з ORM
    class Config:
        from_attributes = True


# Модель для створення нового автора (вхід)
class AuthorClient(BaseModel):
    name: str = Field(min_length = 3, max_length = 30, description = "Ім'я автора")


# Модель для повернення автора з БД (вихід - при поверненні з API ми вже знаємо id та список книг автора)
class AuthorDB(AuthorClient):
    id: int
    books: List[BookDB] = []
    # конфігурація, яка вказує що ми хочемо зробити Pydantic модель сумісною з ORM
    class Config:
        from_attributes = True