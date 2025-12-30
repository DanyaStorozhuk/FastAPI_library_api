from fastapi import Depends, FastAPI, HTTPException, Request, Form
from sqlalchemy.orm import Session

from db import crud, models, schemas
from db.database import SessionLocal, engine

from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse


from typing import List


# створюємо таблиці в базі даних, якщо вони ще не існують
models.Base.metadata.create_all(bind = engine)

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


# Залежність
# Її суть: створювати сесію для кожного запиту, а коли запит закінчується то закривати її 
def get_db():
    # створюємо об'єкт-сесію SQLAlchemy
    db = SessionLocal()
    try:
        # віддає сесію коду, що її потребує (наприклад, роуту)
        yield db
    finally:
        # закриває з’єднання після завершення запиту
        db.close()



@app.get("/",response_class = HTMLResponse)
def start_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("base.html", {"request": request, "authors":crud.read_authors(db=db)})






# маршрут для отримання всіх авторів
@app.get("/authors/", response_class = HTMLResponse)
def read_authors(reques: Request, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    #return templates.TemplateResponse("authors.html", {"request": request, "authors": crud.read_authors(db=db)})
    return templates.TemplateResponse("authors.html", {"request": reques, "authors": crud.read_authors(db=db)})

# створення нового автора
@app.post("/authors/create")
def create_author(request: Request, name: str = Form(...), db: Session = Depends(get_db)):
    author = schemas.AuthorClient(name=name)
    crud.create_author(db=db, author=author)
    return RedirectResponse(url="/authors/", status_code=303)

@app.get("/authors/create", response_class=HTMLResponse)
def create_author_page(request: Request):
    return templates.TemplateResponse("create_author.html", {"request": request})


# маршрут для отримання конкретного автора по його id
@app.get("/authors/{author_id}", response_model = schemas.AuthorDB)
def read_author(author_id: int, db: Session = Depends(get_db)):
    db_author = crud.read_author(db, author_id = author_id)

    if db_author is None:
        raise HTTPException(status_code=404, detail="Author not found")
    
    return db_author



# Сторінка створення книги конкретному автору
@app.get("/create_book/{author_id}", response_class=HTMLResponse)
def creare_book_page(reques:Request, author_id:int):
    return templates.TemplateResponse("create_book.html", {"request": reques, "author_id": author_id})





# маршрут для створення книг для конкретного автора
@app.post("/authors/{author_id}/books/", response_class=HTMLResponse)
def create_book_for_author(request: Request, author_id: int, title =Form(...), pages=Form(...), db: Session = Depends(get_db)):
    book = schemas.BookClient(title = title, pages = pages)
    crud.create_author_book(db = db, book = book, author_id = author_id)
    return templates.TemplateResponse("authors.html", {"request":request, "authors": crud.read_authors(db)})

# для HTML
@app.get("/books/", response_class=HTMLResponse)
def read_books(request: Request, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    books = crud.read_books(db, skip=skip, limit=limit)
    return templates.TemplateResponse("books.html", {"request": request, "books": books})


# для API (JSON)
@app.get("/books/api/", response_model=List[schemas.BookDB])
def read_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.read_books(db, skip=skip, limit=limit)


# маршрут для видалення книги для конкретного автора
@app.post("/delete_book/{author_id}/{title}/", response_class = HTMLResponse)
def delete_book(request: Request, author_id: int, title: str, db: Session = Depends(get_db)):
    crud.delete_author_book(db = db, title = title, author_id = author_id)
    return templates.TemplateResponse("books.html", {"request":request, "books": crud.read_books(db)})