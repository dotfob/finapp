from pydantic import BaseModel
from datetime import date


class QuickExpenseIn(BaseModel):
    account_id: str
    amount: float
    due_date: date
    category_id: str | None = None
    payee_id: str | None = None
    notes: str | None = None


class ExpenseQuickOut(BaseModel):
    expense_id: str
    expense_item_id: str
    status: str
