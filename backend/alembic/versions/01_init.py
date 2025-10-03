from alembic import op
import sqlalchemy as sa

# Revisão
revision = "01_init"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Extensão UUID
    op.execute('CREATE EXTENSION IF NOT EXISTS "uuid-ossp";')

    # Tabelas
    op.create_table(
        "users",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("email", sa.Text, nullable=False, unique=True),
        sa.Column("password_hash", sa.Text, nullable=False),
        sa.Column("full_name", sa.Text),
        sa.Column("created_at", sa.TIMESTAMP(timezone=True), server_default=sa.text("now()")),
        sa.Column("updated_at", sa.TIMESTAMP(timezone=True), server_default=sa.text("now()")),
    )

    op.create_table(
        "accounts",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("user_id", sa.UUID, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("type", sa.Text, nullable=False),
        sa.Column("currency", sa.CHAR(3), nullable=False, server_default="BRL"),
        sa.Column("is_default", sa.Boolean, nullable=False, server_default=sa.text("false")),
        sa.Column("created_at", sa.TIMESTAMP(timezone=True), server_default=sa.text("now()")),
    )

    op.create_table(
        "categories",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("user_id", sa.UUID, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("type", sa.Text, nullable=False),  # 'income' | 'expense'
        sa.Column("parent_id", sa.UUID, sa.ForeignKey("categories.id", ondelete="SET NULL")),
    )

    op.create_table(
        "payees",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("user_id", sa.UUID, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.Text, nullable=False),
    )

    op.create_table(
        "income_sources",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("user_id", sa.UUID, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("kind", sa.Text, nullable=False),
        sa.Column("notes", sa.Text),
    )

    op.create_table(
        "incomes",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("user_id", sa.UUID, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("account_id", sa.UUID, sa.ForeignKey("accounts.id"), nullable=False),
        sa.Column("source_id", sa.UUID, sa.ForeignKey("income_sources.id", ondelete="SET NULL")),
        sa.Column("category_id", sa.UUID, sa.ForeignKey("categories.id", ondelete="SET NULL")),
        sa.Column("amount", sa.Numeric(14, 2), nullable=False),
        sa.Column("occurred_at", sa.Date, nullable=False),
        sa.Column("description", sa.Text),
    )

    op.create_table(
        "expenses",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("user_id", sa.UUID, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("payee_id", sa.UUID, sa.ForeignKey("payees.id", ondelete="SET NULL")),
        sa.Column("category_id", sa.UUID, sa.ForeignKey("categories.id", ondelete="SET NULL")),
        sa.Column("quick", sa.Boolean, nullable=False, server_default=sa.text("true")),
        sa.Column("notes", sa.Text),
        sa.Column("created_at", sa.TIMESTAMP(timezone=True), server_default=sa.text("now()")),
    )

    op.create_table(
        "expense_items",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("expense_id", sa.UUID, sa.ForeignKey("expenses.id", ondelete="CASCADE"), nullable=False),
        sa.Column("account_id", sa.UUID, sa.ForeignKey("accounts.id"), nullable=False),
        sa.Column("amount", sa.Numeric(14, 2), nullable=False),
        sa.Column("due_date", sa.Date, nullable=False),
        sa.Column("paid_at", sa.Date),
        sa.Column("status", sa.Text, nullable=False, server_default=sa.text("'pending'")),
    )

    op.create_table(
        "recurring_rules",
        sa.Column("id", sa.UUID, primary_key=True, server_default=sa.text("uuid_generate_v4()")),
        sa.Column("user_id", sa.UUID, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("template_expense_id", sa.UUID, sa.ForeignKey("expenses.id", ondelete="CASCADE")),
        sa.Column("frequency", sa.Text, nullable=False),  # 'monthly' | 'yearly' | ...
        sa.Column("interval", sa.Integer, nullable=False, server_default=sa.text("1")),
        sa.Column("next_run", sa.Date, nullable=False),
        sa.Column("ends_on", sa.Date),
    )

    # Constraints específicas
    op.create_unique_constraint(
        "uq_cat_user_name_type", "categories", ["user_id", "name", "type"]
    )

    # Índices (todos após as tabelas)
    op.create_index("idx_accounts_user", "accounts", ["user_id"])
    op.create_index("idx_payees_user", "payees", ["user_id"])
    op.create_index("idx_incomes_user_date", "incomes", ["user_id", "occurred_at"])
    op.create_index("idx_expense_items_due", "expense_items", ["due_date", "status"])

def downgrade():
    op.drop_index("idx_expense_items_due", table_name="expense_items")
    op.drop_index("idx_incomes_user_date", table_name="incomes")
    op.drop_index("idx_payees_user", table_name="payees")
    op.drop_index("idx_accounts_user", table_name="accounts")

    op.drop_constraint("uq_cat_user_name_type", "categories", type_="unique")

    op.drop_table("recurring_rules")
    op.drop_table("expense_items")
    op.drop_table("expenses")
    op.drop_table("incomes")
    op.drop_table("income_sources")
    op.drop_table("payees")
    op.drop_table("categories")
    op.drop_table("accounts")
    op.drop_table("users")

