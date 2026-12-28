from sqlalchemy.orm import DeclarativeBase, Session
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.exc import IntegrityError
from sqlalchemy import MetaData, Table
from typing import List, Optional


engine = create_engine("sqlite+pysqlite:///C:/UDEMY/PYTHON/Equity-Portfolio-Analyzer/portfolio.db", echo=True)
metadata = MetaData()

class Base(DeclarativeBase):
    pass

class Stock(Base):
    __tablename__ = "stocks"

    symbol: Mapped[str] = mapped_column(String(10), primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    quantity: Mapped[float] = mapped_column(Float)
    avg_cost: Mapped[float] = mapped_column(Float)

    def __repr__(self) -> str:
        return f"Stock(symbol={self.symbol!r}, name={self.name!r}, \
            quantity={self.quantity!r}, avg_cost={self.avg_cost!r})"
    
    def to_dict(self):
        return {column.name : getattr(self, column.name)
        for column in self.__table__.columns}


class Benchmarking(Base):
    __tablename__ = "benchmarking"

    date: Mapped[str] = mapped_column(String(10), primary_key=True)
    nifty50_close: Mapped[float] = mapped_column(Float)
    portfolio_atcost: Mapped[float] = mapped_column(Float,nullable=True, default=0.0)
    portfolio_atmarket: Mapped[float] = mapped_column(Float,nullable=True, default=0.0)
    total_realised_gain: Mapped[float] = mapped_column(Float, nullable=True, default=0.0)

    def __repr__(self) -> str:
        return f"Benchmarking(date={self.date!r}, nifty50_close={self.nifty50_close!r}, \
            portfolio_atcost={self.portfolio_atcost!r}, portfolio_atmarket={self.portfolio_atmarket!r}, \
            total_realised_gain={self.total_realised_gain!r})"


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

# Daily_Transaction.__table__.create(
#     bind=engine,
#     checkfirst=True
# )

# upload portfolio from google sheet to sqllite db
def save_portfolio_to_db(portfolio):

    with Session(engine) as session:
        for stock in portfolio:
            print(f"Symbol1: {stock["symbol"]}, Name: {stock["name"]}, Quantity: {stock["quantity"]}, Avg Cost: {stock["avg_cost"]}")

            new_stock = Stock(
                symbol=stock.get("symbol"),
                name=stock.get("name"),
                quantity=float(stock.get("quantity", 0)),
                avg_cost=float(stock.get("avg_cost", 0))
            )
            session.add(new_stock)
           
        try:    
            session.commit()
        except IntegrityError as e :
            print(f"Stock: {new_stock.symbol} already exists. {e}")
            session.rollback()
            raise
        return 200
        


# read portfolio data from SQLite database 
def read_portfolio_from_db():
    with Session(engine) as session:
        stocks = session.query(Stock).all()
        return stocks


def read_stock_from_db(query_stock):
    with Session(engine) as session:
        stock = session.query(Stock).filter_by(symbol=query_stock).one()
        #print (f" After query: {stock.symbol}")
        return stock

def add_stock_to_db(symbol,name,quantity, avg_cost):
    with Session(engine) as session:
        new_stock = Stock(
            symbol=symbol,
            name=name,
            quantity=quantity,
            avg_cost=avg_cost        
        )
    
        posted_stock = session.add(new_stock)
        session.commit()
        return posted_stock

def update_stock_to_db(symbol,new_quantity, new_avg_cost):
    with Session(engine) as session:
        stock = session.query(Stock).get(symbol)
        if stock:
            stock.quantity = new_quantity
            stock.avg_cost = new_avg_cost
            response = session.commit()
            return 200
        else:
            return 404

def delete_stock_from_db(symbol):
    with Session(engine) as session:
        stock = session.query(Stock).get(symbol)
        if stock:
            session.delete(stock)
            session.commit()
            return 200
        else:
            return 404