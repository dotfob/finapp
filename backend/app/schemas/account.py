from pydantic import BaseModel


class AccountIn(BaseModel):
    name: str
    type: str # 'cash'|'checking'|'savings'|'credit_card'|'investment'|'other'
    currency: str = 'BRL'
    is_default: bool = False


class AccountOut(AccountIn):
    id: str
