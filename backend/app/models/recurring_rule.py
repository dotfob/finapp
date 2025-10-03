from sqlalchemy import Column, Text, Integer, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from app.db.base import Base


class RecurringRule(Base):
    __tablename__ = "recurring_rules"
    id = Column(UUID(as_uuid=True), primary_key=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    template_expense_id = Column(UUID(as_uuid=True), ForeignKey('expenses.id', ondelete='CASCADE'))
    frequency = Column(Text, nullable=False)
    interval = Column(Integer, nullable=False, server_default='1')
    next_run = Column(Date, nullable=False)
    ends_on = Column(Date)
