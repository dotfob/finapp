from sqlalchemy.orm import Session
from app.models.expense import Expense
from app.models.expense_item import ExpenseItem
from uuid import uuid4


async def create_quick_expense(db: Session, *, user_id: str, account_id: str, amount: float, due_date, category_id=None, payee_id=None, notes=None):
    exp = Expense(id=uuid4(), user_id=user_id, category_id=category_id, payee_id=payee_id, quick=True, notes=notes)
    db.add(exp)
    db.flush()
    item = ExpenseItem(id=uuid4(), expense_id=exp.id, account_id=account_id, amount=amount, due_date=due_date, status='pending')
    db.add(item)
    db.commit()
    db.refresh(exp)
    db.refresh(item)
    return exp, item
