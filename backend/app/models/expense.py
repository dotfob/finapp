from sqlalchemy import Column, Text, Boolean, ForeignKey, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.base import Base


class Expense(Base):
    __tablename__ = "expenses"
    id = Column(UUID(as_uuid=True), primary_key=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    payee_id = Column(UUID(as_uuid=True), ForeignKey('payees.id', ondelete='SET NULL'))
    category_id = Column(UUID(as_uuid=True), ForeignKey('categories.id', ondelete='SET NULL'))
    quick = Column(Boolean, nullable=False, server_default='true')
    notes = Column(Text)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
