from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime, date
from app.models import UserRole, LoanStatus, ReservationStatus


class RegisterRequest(BaseModel):
    full_name : str = Field(...,min_length=2,max_length=100)
    email : EmailStr
    password :str = Field(...,min_length=8)

class LoginRequest(BaseModel):
    email :EmailStr
    password : str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int = 3600

# --- USER SCHEMAS ---

class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str = Field(..., min_length=8)
    phone: Optional[str] = None
    role: Optional[UserRole] = UserRole.MEMBER

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None

class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    role: UserRole
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class UserListResponse(BaseModel):
    total: int
    page: int
    limit: int
    items: List[UserResponse]


# --- AUTHOR SCHEMAS ---

class AuthorCreate(BaseModel):
    name: str
    biography: Optional[str] = None
    country: Optional[str] = None

class Author(BaseModel):
    id: int
    name: str
    biography: Optional[str] = None
    country: Optional[str] = None

    class Config:
        from_attributes = True


# --- CATEGORY SCHEMAS ---

class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None

class Category(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    class Config:
        from_attributes = True


# --- BOOK SCHEMAS ---

class BookCreate(BaseModel):
    title: str = Field(..., min_length=1)
    isbn: str = Field(..., max_length=20)
    description: Optional[str] = None
    publisher: Optional[str] = None
    published_year: Optional[int] = Field(None, ge=1000)
    author_id: int
    category_id: int
    total_copies: int = Field(..., ge=1)

class BookUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    publisher: Optional[str] = None
    published_year: Optional[int] = None
    author_id: Optional[int] = None
    category_id: Optional[int] = None
    total_copies: Optional[int] = Field(None, ge=1)

class BookResponse(BaseModel):
    id: int
    title: str
    isbn: str
    description: Optional[str] = None
    publisher: Optional[str] = None
    published_year: Optional[int] = None
    author_id: int
    category_id: int
    total_copies: int
    available_copies: int
    created_at: datetime

    class Config:
        from_attributes = True

class BookListResponse(BaseModel):
    total: int
    page: int
    limit: int
    items: List[BookResponse]


# --- LOAN SCHEMAS ---

class LoanCreate(BaseModel):
    user_id: int
    book_id: int

class LoanResponse(BaseModel):
    id: int
    user_id: int
    book_id: int
    borrowed_at: datetime
    due_date: date
    returned_at: Optional[datetime] = None
    status: LoanStatus

    class Config:
        from_attributes = True

class LoanListResponse(BaseModel):
    total: int
    page: int
    limit: int
    items: List[LoanResponse]


# --- RESERVATION SCHEMAS ---

class ReservationCreate(BaseModel):
    book_id: int

class Reservation(BaseModel):
    id: int
    user_id: int
    book_id: int
    reserved_at: datetime
    status: ReservationStatus

    class Config:
        from_attributes = True


# --- FINE SCHEMAS ---

class Fine(BaseModel):
    id: int
    loan_id: int
    user_id: int
    amount: float
    currency: str = "LKR"
    paid: bool
    created_at: datetime

    class Config:
        from_attributes = True

class FineListResponse(BaseModel):
    total: int
    page: int
    limit: int
    items: List[Fine]


# --- DASHBOARD SCHEMA ---

class DashboardResponse(BaseModel):
    total_books: int
    total_members: int
    borrowed_books: int
    available_books: int
    overdue_books: int
    pending_reservations: int
    unpaid_fines: float
