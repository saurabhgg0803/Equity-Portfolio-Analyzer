from sqlalchemy.orm import DeclarativeBase, Session
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import select, update, delete, insert
from sqlalchemy import MetaData, Table
from typing import List, Optional


engine = create_engine("sqlite+pysqlite:///C:/UDEMY/PYTHON/day-96-stock-portfolio-tracker/portfolio.db", echo=True)
metadata = MetaData()

class Base(DeclarativeBase):
    pass

# class Stock(Base):
#     __tablename__ = "stocks"

#     symbol: Mapped[str] = mapped_column(String(10), primary_key=True)
#     name: Mapped[str] = mapped_column(String(50))
#     quantity: Mapped[float] = mapped_column(Float)
#     avg_cost: Mapped[float] = mapped_column(Float)

#     def __repr__(self) -> str:
#         return f"Stock(symbol={self.symbol!r}, name={self.name!r}, \
#             quantity={self.quantity!r}, avg_cost={self.avg_cost!r})"


# class Benchmarking(Base):
#     __tablename__ = "benchmarking"

#     date: Mapped[str] = mapped_column(String(10), primary_key=True)
#     nifty50_close: Mapped[float] = mapped_column(Float)
#     portfolio_atcost: Mapped[float] = mapped_column(Float,nullable=True, default=0.0)
#     portfolio_atmarket: Mapped[float] = mapped_column(Float,nullable=True, default=0.0)
#     total_realised_gain: Mapped[float] = mapped_column(Float, nullable=True, default=0.0)

#     def __repr__(self) -> str:
#         return f"Benchmarking(date={self.date!r}, nifty50_close={self.nifty50_close!r}, \
#             portfolio_atcost={self.portfolio_atcost!r}, portfolio_atmarket={self.portfolio_atmarket!r}, \
#             total_realised_gain={self.total_realised_gain!r})"


class Daily_Transaction(Base):
    __tablename__ = "daily_transactions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    date: Mapped[str] = mapped_column(String(10))
    symbol: Mapped[str] = mapped_column(String(10))
    transaction_type: Mapped[str] = mapped_column(String(4))  # 'BUY' or 'SELL'
    quantity: Mapped[float] = mapped_column(Float)
    avg_cost: Mapped[float] = mapped_column(Float, nullable=True, default=0.0)
    price: Mapped[float] = mapped_column(Float)

    def __repr__(self) -> str:
        return f"Daily_Transaction(id={self.id!r}, date={self.date!r}, symbol={self.symbol!r}, \
            transaction_type={self.transaction_type!r}, quantity={self.quantity!r}, avg_cost={self.avg_cost!r}, price={self.price!r})"

#Base.metadata.create_all(engine)

Daily_Transaction.__table__.create(
    bind=engine,
    checkfirst=True
)
