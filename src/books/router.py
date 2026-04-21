# src/api/routers/book_router.py
from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from books.dependencies import get_book_service
from books.schemas import BookDto, CreateBookDto
from books.service import BookService
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession


book_router = APIRouter(tags=["Books"])
book_service = get_book_service

@book_router.post("", status_code=201, response_model=BookDto)
async def save_book(data: CreateBookDto, service: BookService = Depends(book_service)):
    return await service.save_book(data)