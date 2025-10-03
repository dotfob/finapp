# backend/app/db/base.py
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

# 🔽 IMPORTANTE: importe todos os modelos aqui
# Isso garante que as tabelas estejam registradas no metadata
from app.models import (  # noqa: F401
    user,            # users
    account,         # accounts
    category,        # categories
    payee,           # payees
    income_source,   # income_sources
    income,          # incomes
    expense,         # expenses
    expense_item,    # expense_items
    recurring_rule,  # recurring_rules
)

