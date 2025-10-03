from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import uuid4
from app.core.deps import get_db, get_current_user, TokenUser
from app.models.account import Account
from app.schemas.account import AccountIn, AccountOut


router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.get("/", response_model=list[AccountOut])
def list_accounts(db: Session = Depends(get_db), user: TokenUser = Depends(get_current_user)):
    rows = db.query(Account).filter(Account.user_id == user.sub).all()
    return [AccountOut(id=str(r.id), name=r.name, type=r.type, currency=r.currency, is_default=r.is_default) for r in rows]


@router.post("/", response_model=AccountOut)
def create_account(payload: AccountIn, db: Session = Depends(get_db), user: TokenUser = Depends(get_current_user)):
    acc = Account(id=uuid4(), user_id=user.sub, name=payload.name, type=payload.type, currency=payload.currency, is_default=payload.is_default)
    db.add(acc)
    db.commit()
    db.refresh(acc)
    return AccountOut(id=str(acc.id), name=acc.name, type=acc.type, currency=acc.currency, is_default=acc.is_default)
