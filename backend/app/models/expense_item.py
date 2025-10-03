from sqlalchemy import Column, Text, Numeric, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from app.db.base import Base


class ExpenseItem(Base):
    __tablename__ = "expense_items"
    id = Column(UUID(as_uuid=True), primary_key=True)
    expense_id = Column(UUID(as_uuid=True), ForeignKey('expenses.id', ondelete='CASCADE'), nullable=False)
    account_id = Column(UUID(as_uuid=True), ForeignKey('accounts.id'), nullable=False)
    amount = Column(Numeric(14,2), nullable=False)
    due_date = Column(Date, nullable=False)
    paid_at = Column(Date)
    status = Column(Text, nullable=False, server_default='pending')
