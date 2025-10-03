from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_user, TokenUser
from app.schemas.expense import QuickExpenseIn, ExpenseQuickOut
from app.services.expenses import create_quick_expense


router = APIRouter(prefix="/expenses", tags=["expenses"])


@router.post("/quick", response_model=ExpenseQuickOut)
async def quick(payload: QuickExpenseIn, db: Session = Depends(get_db), user: TokenUser = Depends(get_current_user)):
    exp, item = await create_quick_expense(db, user_id=user.sub, account_id=payload.account_id, amount=payload.amount, due_date=payload.due_date, category_id=payload.category_id, payee_id=payload.payee_id, notes=payload.notes)
    return ExpenseQuickOut(expense_id=str(exp.id), expense_item_id=str(item.id), status=item.status)
