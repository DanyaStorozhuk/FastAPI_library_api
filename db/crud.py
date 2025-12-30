# скрипт crud.py для взаємодії з даними в базі

from sqlalchemy.orm import Session
from . import models, schemas


# Функція, яка повертає конкретного автора (по його id)
def read_author(db: Session, author_id: int):
    return db.query(models.Author).filter(models.Author.id == author_id).first()


# Функція, яка повертає всіх авторів
def read_authors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Author).offset(skip).limit(limit).all()


# Функція, яка створює нового автора і додає його в базу даних
def create_author(db: Session, author: schemas.AuthorClient):
    db_author = models.Author(name = author.name)
    # додавання екземпляра db_author до сеансу бази даних
    db.add(db_author)
    # фіксація змін в базі даних (щоб вони були збережені)
    db.commit()
    # оновлення екземпляру db_author (щоб він містив будь-які нові дані з бази даних, наприклад згенерований ідентифікатор)
    db.refresh(db_author)
    return db_author


# Функція, яка повертає всі книги
def read_books(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Book).offset(skip).limit(limit).all()


# Функція, яка створює нову книгу у конкретного автора
def create_author_book(db: Session, book: schemas.BookClient, author_id: int):
    db_book = models.Book(**book.dict(), author_id = author_id)
    # додавання екземпляра db_book до сеансу бази даних
    db.add(db_book)
    # фіксація змін в базі даних (щоб вони були збережені)
    db.commit()
    # оновлення екземпляру db_book (щоб він містив будь-які нові дані з бази даних, наприклад згенерований ідентифікатор)
    db.refresh(db_book)
    return db_book


# Функція, яка видаляє книгу у конкретного автора
def delete_author_book(db: Session, title: str, author_id: int):
    db_book = db.query(models.Book).filter(models.Book.title == title, models.Book.author_id == author_id).first()

    if db_book is None:
        return {"message": "Book or author was not found"}
    
    db.delete(db_book)
    # фіксація змін в базі даних (щоб вони були збережені)
    db.commit()
    return {"message": "Book was deleted successfully"}