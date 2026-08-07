from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.book_schema import (
    BookCreateSchema,
    BookUpdateSchema,
    BookResponseSchema,
)
from services import book_service

router = APIRouter(prefix="/api/v1/books", tags=["Book Controller"])


@router.get("/search", response_model=List[BookResponseSchema])
def search_books(
    query: str = Query(...),
    db: Session = Depends(get_db),
):
    return book_service.search_books(db, query=query)


@router.get("/borrow-warning", response_model=List[BookResponseSchema])
def borrow_warning(
    threshold: int = Query(5),
    db: Session = Depends(get_db),
):
    return book_service.get_borrow_warning(db, threshold=threshold)


@router.get("/top-borrowed", response_model=List[BookResponseSchema])
def top_borrowed(
    limit: int = Query(5),
    db: Session = Depends(get_db),
):
    return book_service.get_top_borrowed(db, limit=limit)


@router.post("", response_model=BookResponseSchema, status_code=status.HTTP_201_CREATED)
@router.post("/", response_model=BookResponseSchema, status_code=status.HTTP_201_CREATED, include_in_schema=False)
def create_book(book_data: BookCreateSchema, db: Session = Depends(get_db)):
    return book_service.create_book(db, book_data)


@router.get("", response_model=List[BookResponseSchema])
@router.get("/", response_model=List[BookResponseSchema], include_in_schema=False)
def get_all_books(db: Session = Depends(get_db)):
    return book_service.get_all_books(db)


@router.get("/{id}", response_model=BookResponseSchema)
def get_book_by_id(id: int, db: Session = Depends(get_db)):
    book = book_service.get_book_by_id(db, id)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {id} not found",
        )
    return book


@router.put("/{id}", response_model=BookResponseSchema)
def update_book(
    id: int, book_data: BookUpdateSchema, db: Session = Depends(get_db)
):
    updated_book = book_service.update_book(db, id, book_data)
    if not updated_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {id} not found",
        )
    return updated_book


@router.delete("/{id}", status_code=status.HTTP_200_OK)
def delete_book(id: int, db: Session = Depends(get_db)):
    success = book_service.delete_book(db, id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {id} not found",
        )
    return {"message": f"Book with id {id} successfully deleted"}
