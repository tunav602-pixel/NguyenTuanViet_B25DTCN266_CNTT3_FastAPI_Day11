from fastapi import FastAPI
from database import engine, Base, SessionLocal
from models.book_model import BookModel
from routers import book_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management API v2",
    version="2.0.0",
)


def seed_initial_data():
    db = SessionLocal()
    try:
        if db.query(BookModel).count() == 0:
            sample_books = [
                BookModel(
                    id=1,
                    title="Lập Trình Python Cơ Bản",
                    author="Nguyễn Văn An",
                    category="Công Nghệ",
                    price=120000.0,
                    borrow_count=45,
                    available_quantity=3,
                ),
                BookModel(
                    id=2,
                    title="FastAPI Web Architecture",
                    author="Trần Thị Bình",
                    category="Công Nghệ",
                    price=250000.0,
                    borrow_count=12,
                    available_quantity=15,
                ),
                BookModel(
                    id=3,
                    title="MySQL & SQLAlchemy Masterclass",
                    author="Lê Hoàng Cường",
                    category="Cơ Sở Dữ Liệu",
                    price=180000.0,
                    borrow_count=88,
                    available_quantity=2,
                ),
            ]
            db.add_all(sample_books)
            db.commit()
    finally:
        db.close()


seed_initial_data()

app.include_router(book_router.router)


@app.get("/", tags=["Root"])
def read_root():
    return {
        "message": "Welcome to Library Management API v2",
        "docs_url": "/docs",
    }
