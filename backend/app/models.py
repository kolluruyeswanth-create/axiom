# SQLAlchemy models define the storage structure and relationships used by the MOM tracker.
from datetime import date, datetime 
from typing import Optional 
 
from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, Text, func 
from sqlalchemy.orm import Mapped, mapped_column, relationship 
 
from .database import Base 
 
 
class TimestampMixin: 
    created_at: Mapped[datetime] = mapped_column( 
        DateTime(timezone=True), 
        server_default=func.now(), 
        nullable=False, 
    ) 
 
 
class Department(TimestampMixin, Base): 
    __tablename__ = 'departments' 
 
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True) 
    name: Mapped[str] = mapped_column(String(255), nullable=False, unique=True, index=True) 
    manager: Mapped[Optional[str]] = mapped_column(String(255), nullable=True) 
 
    users: Mapped[list['User']] = relationship(back_populates='department') 
 
 
class User(TimestampMixin, Base): 
    __tablename__ = 'users' 
 
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True) 
    name: Mapped[str] = mapped_column(String(255), nullable=False) 
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True) 
    department_id: Mapped[Optional[int]] = mapped_column( 
        ForeignKey('departments.id', ondelete='SET NULL'), 
        nullable=True, 
        index=True, 
    ) 
    role: Mapped[str] = mapped_column(String(100), nullable=False) 
 
    department: Mapped[Optional['Department']] = relationship(back_populates='users') 
 
 
class Meeting(TimestampMixin, Base): 
    __tablename__ = 'meetings' 
 
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True) 
    title: Mapped[str] = mapped_column(String(255), nullable=False) 
    venue: Mapped[Optional[str]] = mapped_column(String(255), nullable=True) 
    meeting_date: Mapped[date] = mapped_column(Date, nullable=False, index=True) 
    reference_no: Mapped[Optional[str]] = mapped_column(String(100), nullable=True, unique=True) 
    mom_file_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True) 
 
    tasks: Mapped[list['Task']] = relationship( 
        back_populates='meeting', 
        cascade='all, delete-orphan', 
    ) 
 
 
class Task(Base): 
    __tablename__ = 'tasks' 
 
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True) 
    meeting_id: Mapped[int] = mapped_column(ForeignKey('meetings.id', ondelete='CASCADE'), nullable=False, index=True) 
    agenda_no: Mapped[Optional[str]] = mapped_column(String(50), nullable=True) 
    task_description: Mapped[str] = mapped_column(Text, nullable=False) 
    assigned_to: Mapped[Optional[str]] = mapped_column(String(255), nullable=True) 
    deadline: Mapped[Optional[date]] = mapped_column(Date, nullable=True) 
    follow_up_by: Mapped[Optional[str]] = mapped_column(String(255), nullable=True) 
    completed_on: Mapped[Optional[date]] = mapped_column(Date, nullable=True) 
    status: Mapped[str] = mapped_column(String(50), nullable=False, default='open') 
    created_at: Mapped[datetime] = mapped_column( 
        DateTime(timezone=True), 
        server_default=func.now(), 
        nullable=False, 
    ) 
    updated_at: Mapped[datetime] = mapped_column( 
        DateTime(timezone=True), 
        server_default=func.now(), 
        nullable=False, 
        onupdate=func.now(), 
    ) 
 
    meeting: Mapped['Meeting'] = relationship(back_populates='tasks')
