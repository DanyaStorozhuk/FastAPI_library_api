# Library Manager

Library API is a server-side web application designed for managing and maintaining library data. It is built using FastAPI, with SQLAlchemy handling database operations and Jinja2 used to generate the HTML interface.
The system implements secure JWT-based authentication, allowing controlled access to creating, viewing, and deleting information about authors and books.

## Features
- A complete workflow for managing authors and books has been implemented, including creating, viewing, and deleting records.
- The system supports adding books to a specific author and viewing all associated books.
- A lightweight relational SQLite database is used to store information about users, authors, and books.
- The user interface is built with responsive HTML templates using Jinja2, ensuring proper display across different devices.

## Project Structure
```
FastAPI_library_api/
├── db/
│   ├── __init__.py
│   ├── crud.py         # Database operations (CRUD)
│   ├── database.py     # Database setup and configuration
│   ├── models.py       # SQLAlchemy models
│   ├── schemas.py      # Pydantic schemas for validation
├── static/             # Static files (CSS)
├── templates/          # Jinja2 HTML templates
│   ├── authors.html
│   ├── base.html
│   ├── books.html
│   ├── create_author.html
│   ├── create_book.html
├── main.py             # FastAPI application
├── README.md           # Project documentation
```

## Requirements
- Python 3.8+
- Dependencies (listed in `requirements.txt`):
  - `fastapi`
  - `sqlalchemy`
  - `jose[python-jwt]`
  - `passlib[bcrypt]`
  - `jinja2`
  - `python-multipart`

## Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/DanyaStorozhuk/FastAPI_library_api.git
   cd FastAPI_library_api
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   uvicorn main:app --reload
   ```
   The application will be available at `http://localhost:8000`.

## Usage
1. **Access the application**:
   - Open `http://localhost:8000` in your browser to view the start page.

2. **Application Features**:
    - **Authors**: Browse the list of authors (`/authors`), add new authors (`/create_author`), or remove existing ones.
    - **Books**: View all books (`/books`), add books to a specific author (`/create_book/{author_id}`), and delete books from the library.


3. **API Endpoints**:
   - `POST /create_author/`: Create a new author.
   - `POST /authors/{author_id}/books/`: Create a book for a specific author.
   - `POST /delete_book/{author_id}/{title}`: Delete a book.
   - `POST /delete_author/{author_id}`: Delete an author.

## Database
- This project relies on an SQLite database (`library.db`) to store all application data.
- Database tables are automatically generated when the application starts (`models.Base.metadata.create_all`).
- The main models are `User`, `Author`, and `Book`, with relationships defined in `models.py`.

## Security
- Certain routes (`/create_book`, `/delete_book`, `/delete_author`) are protected and require a valid JWT token to access.


## Templates
- The application uses Jinja2 templates to render HTML pages.
- `authors.html`: Shows the list of all authors.
- `base.html`: Base template with navigation.
- `books.html`: Displays the list of all books.
- `create_author.html`: Form for adding a new author.
- `create_book.html`: Form for adding a new book.

## Testing
- Make sure all dependencies are installed.
- You can use a testing framework like `pytest` to write and run tests (tests are not included in this project).



## Screenshots

### HomePage
![Home Screenshot](screens/Start_Page.png)

### Authors List Page
![Authors List Screenshot](screens/List_authros.png)

### List Books
![List Books Screenshot](screens/List_book.png)

### Create Book Page
![Books Create Screenshot](screens/create_book_author.png)

### Create Author
![Create Author Screenshot](screens/Create_authors.png)