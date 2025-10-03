from sqlalchemy import Column, Text, Numeric, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from app.db.base import Base


class Income(Base):
    __tablename__ = "incomes"
    id = Column(UUID(as_uuid=True), primary_key=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    account_id = Column(UUID(as_uuid=True), ForeignKey('accounts.id'), nullable=False)
    source_id = Column(UUID(as_uuid=True), ForeignKey('income_sources.id', ondelete='SET NULL'))
    category_id = Column(UUID(as_uuid=True), ForeignKey('categories.id', ondelete='SET NULL'))
    amount = Column(Numeric(14,2), nullable=False)
    occurred_at = Column(Date, nullable=False)
    description = Column(Text)
