from typing import List, Optional
from sqlalchemy import or_
from sqlalchemy.orm import Session

from models.book_model import BookModel
from schemas.book_schema import BookCreateSchema, BookUpdateSchema


def get_all_books(db: Session) -> List[BookModel]:
    return db.query(BookModel).all()


def get_book_by_id(db: Session, book_id: int) -> Optional[BookModel]:
    return db.query(BookModel).filter(BookModel.id == book_id).first()


def create_book(db: Session, book_data: BookCreateSchema) -> BookModel:
    new_book = BookModel(
        title=book_data.title,
        author=book_data.author,
        category=book_data.category,
        price=book_data.price,
        borrow_count=book_data.borrow_count,
        available_quantity=book_data.available_quantity,
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


def update_book(
    db: Session, book_id: int, book_data: BookUpdateSchema
) -> Optional[BookModel]:
    db_book = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not db_book:
        return None

    update_data = book_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)
    return db_book


def delete_book(db: Session, book_id: int) -> bool:
    db_book = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not db_book:
        return False

    db.delete(db_book)
    db.commit()
    return True


def search_books(db: Session, query: str) -> List[BookModel]:
    search_pattern = f"%{query}%"
    return (
        db.query(BookModel)
        .filter(
            or_(
                BookModel.title.ilike(search_pattern),
                BookModel.author.ilike(search_pattern),
                BookModel.category.ilike(search_pattern),
            )
        )
        .all()
    )


def get_borrow_warning(db: Session, threshold: int = 5) -> List[BookModel]:
    return (
        db.query(BookModel)
        .filter(BookModel.available_quantity <= threshold)
        .all()
    )


def get_top_borrowed(db: Session, limit: int = 5) -> List[BookModel]:
    return (
        db.query(BookModel)
        .order_by(BookModel.borrow_count.desc())
        .limit(limit)
        .all()
    )
