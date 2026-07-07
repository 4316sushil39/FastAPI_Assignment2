from fastapi import FastAPI

app = FastAPI()

books = [


        {"id": 1, 
        "title": "The Guide", 
        "author": "R K Narayan", 
        "genre": "Fiction", 
        "language": "English", 
        "available": True},
         
         
        {"id": 2, "title": "Wings of Fire",
        "author": "A P J Abdul Kalam",
        "genre": "Biography",
        "language": "English",
        "available": True},
        
        {"id": 3,
        "title": "Python Basics",
        "author": "Code Team", 
        "genre": "Technology", 
        "language": "English", 
        "available": False},
        {"id": 4,
        "title": "Telugu Stories",
        "author": "Local Autor", 
        "genre": "Fiction", 
        "language": "Telugu", 
        "available": True},
        
        {"id": 5, 
        "title": "Indian History",
        "author": "History Team", 
        "genre": "History", 
        "language": "English", 
        "available": True},
        
        {"id": 6, 
        "title": "Science Facts", 
        "author": "Science Team", 
        "genre": "Science", 
        "language": "Hindi", 
        "available": True
        
        }
    ]


@app.get('/')
def get():
    return {
        "message": "Library API is running"
    }

@app.get("/books/{book_id}")
def get_book(book_id : int):
    for book in books:
        if book['id'] == book_id:
            return book
        
    return {
        "error" : "Book not found"
    }

@app.get("/books")
def get_books(genre: str |None = None):
    if genre is None:
        return books
    
    filtered_books = []

    for book in books:
        if book["genre"] == genre:
            filtered_books.append(book)

    return filtered_books        


@app.get("/books-by-language")
def get_books_by_language(language: str):

    result = []

    for book in books:
        if book["language"] == language:
            result.append(book)

        return result    