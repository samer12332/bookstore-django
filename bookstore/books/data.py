books = [
    {
        "id": 1,
        "title": "Clean Code",
        "brief": "A handbook of agile software craftsmanship.",
        "image": "https://via.placeholder.com/300",
        "no_of_page": 464,
        "price": 40,
    },
    {
        "id": 2,
        "title": "Atomic Habits",
        "brief": "An easy & proven way to build good habits.",
        "image": "https://via.placeholder.com/300",
        "no_of_page": 320,
        "price": 35,
    },
    {
        "id": 3,
        "title": "Deep Work",
        "brief": "Rules for focused success in a distracted world.",
        "image": "https://via.placeholder.com/300",
        "no_of_page": 304,
        "price": 38,
    },
    {
        "id": 4,
        "title": "The Pragmatic Programmer",
        "brief": "Your journey to mastery in modern software development.",
        "image": "https://via.placeholder.com/300",
        "no_of_page": 352,
        "price": 45,
    },
    {
        "id": 5,
        "title": "The Psychology of Money",
        "brief": "Timeless lessons on wealth, greed, and happiness.",
        "image": "https://via.placeholder.com/300",
        "no_of_page": 256,
        "price": 30,
    },
]


def get_all_books():
    return books


def get_book_by_id(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return None
