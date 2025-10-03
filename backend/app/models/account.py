from sqlalchemy import Column, Text, Boolean, ForeignKey, TIMESTAMP, CHAR
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.base import Base


class Account(Base):
    __tablename__ = "accounts"
    id = Column(UUID(as_uuid=True), primary_key=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    name = Column(Text, nullable=False)
    type = Column(Text, nullable=False)
    currency = Column(CHAR(3), nullable=False, server_default='BRL')
    is_default = Column(Boolean, nullable=False, server_default='false')
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
