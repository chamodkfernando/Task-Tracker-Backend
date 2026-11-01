import enum
from database import Base
from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Boolean,func,Date


class UserRole(str,enum.Enum):
    ADMIN = "ADMIN"
    LIBRARIAN = "LIBRARIAN"
    MEMBER = "MEMBER"

class LoanStatus(str,enum.Enum):
    BORROWED = "BORROWED"
    RETURNED = "RETURNED"
    OVERDUE = "OVERDUE"

class ReservationStatus(str,enum.Enum):
    PENDING = "PENDING"
    READY = "READY"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    EXPIRED  = "EXPIRED"

# models

class user(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,index=True)
    full_name = Column(String,nullable=False)
    email = Column(String,index=True)
    password_hash = Column(String,nullable=False)
    phone = Column(String,nullable=False,index=True)
    role = Column(enum(UserRole), default=UserRole.MEMBER , nullable=False)
    is_active = Column(Boolean , default=True)
    created_ate = Column(DateTime , default=func.now())


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer,primary_key=True)
    title = Column(String,nullable=False,index=True)
    isbn = Column(String,nullable=False,index=True)
    description = Column(String)
    available_copies = Column(Integer, default=1 , nullable=False)
    created_at = Column(DateTime , default=func.now())
    publisher = Column(String , nullable=False, index=True)
    published_year = Column(String,nullable=False)
    auhor_id = Column(Integer , ForeignKey="authors.id", nullable=False)
    total_copies = Column(Integer,default=1,nullable=False)
    category_id = Column(Integer , ForeignKey="categories.id",nullable=False)


class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer , index=True , primary_key=True,nullable=False)
    name = Column(String , nullable=False, index=True)
    country = Column(String , nullable=False)
    biography = Column(String)

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer,primary_key=True,index=True,nullable=False)
    name = Column(String,nullable=False , unique=True)
    description = Column(String)


class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer, ForeignKey="users.id", nullable=False)
    book_id = Column(Integer  , ForeignKey="books.id", nullable=False)
    borrowed_at = Column(DateTime , default=func.now())
    due_date = Column(Date,nullable=False)
    returned_at = Column(Date,nullable=False)
    status = Column(enum(LoanStatus),default=LoanStatus.BORROWED,nullable=False)


class Fine(Base):
    __tablename__ = "fines"

    id = Column(Integer,primary_key=True , index=True)
    loan_id = Column(Integer, ForeignKey= "loans.id", nullable=False)
    user_id = Column(Integer, ForeignKey="users.id",nullable=False)
    amount = Column(Integer , nullable=False)
    currency = Column(String,default="LKR")
    paid = Column(Boolean, default=False)
    created_at = Column(DateTime , default=func.now())

class Reservation(Base):
    __tablemname__ = "reservations"

    id = Column(Integer , primary_key=True)
    user_id = Column(Integer, ForeignKey="users.id",nullable=False)
    book_id = Column(Integer, ForeignKey="books.id", nullable=False)
    reserved_at = Column(DateTime, default=func.now())
    status = Column(enum(ReservationStatus), default=ReservationStatus.PENDING , nullable=False)