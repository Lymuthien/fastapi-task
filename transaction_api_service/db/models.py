from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    Enum,
    ForeignKey,
    Numeric,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from transaction_api_service.enums import (
    CurrencyEnum,
    TransactionStatusEnum,
    UserStatusEnum,
)


class Base(DeclarativeBase):
    """Base for all models."""

    type_annotation_map = {
        datetime: DateTime(timezone=True),
        Decimal: Numeric(38, 18),
        CurrencyEnum: Enum(CurrencyEnum, name="currency"),
        UserStatusEnum: Enum(UserStatusEnum, name="user_status"),
        TransactionStatusEnum: Enum(TransactionStatusEnum, name="transaction_status"),
    }


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True)
    status: Mapped[UserStatusEnum] = mapped_column(
        server_default=UserStatusEnum.ACTIVE,
    )
    created: Mapped[datetime] = mapped_column(server_default=func.now(), index=True)

    user_balance: Mapped[list[UserBalance]] = relationship(back_populates="owner")
    transactions: Mapped[list[Transaction]] = relationship(back_populates="user")


class UserBalance(Base):
    __tablename__ = "user_balance"
    __table_args__ = (
        UniqueConstraint(
            "user_id", "currency", name="user_balance_user_currency_unique",
        ),
        CheckConstraint("amount >= 0", name="user_balance_amount_non_negative"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    currency: Mapped[CurrencyEnum]
    amount: Mapped[Decimal] = mapped_column(server_default="0")
    created: Mapped[datetime] = mapped_column(server_default=func.now())

    owner: Mapped[User] = relationship(back_populates="user_balance")


class Transaction(Base):
    __tablename__ = "transaction"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), index=True)
    currency: Mapped[CurrencyEnum]
    amount: Mapped[Decimal]
    status: Mapped[TransactionStatusEnum] = mapped_column(
        server_default=TransactionStatusEnum.PROCESSED,
    )
    created: Mapped[datetime] = mapped_column(server_default=func.now(), index=True)

    user: Mapped[User] = relationship(back_populates="transactions")
