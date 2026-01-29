from sqlalchemy import Column, Integer, String, Date, ForeignKey, create_engine
from sqlalchemy.orm import relationship, declarative_base
from config.database import DatabaseConfig

Base = declarative_base()

class Publisher(Base):
    __tablename__ = 'publisher'
    id = Column(Integer, primary_key=True)
    name = Column(String(length=100), unique=True)

    def __repr__(self):
        return f"Publisher(id={self.id}, name='{self.name}')"


class Book(Base):
    __tablename__ = 'book'
    id = Column(Integer, primary_key=True)
    title = Column(String(length=100), unique=True)
    publisher_id = Column(Integer, ForeignKey('publisher.id'), nullable=False)
    publisher = relationship("Publisher", backref="books")

    def __repr__(self):
        return f"Book(id={self.id}, title='{self.title}', publisher_id={self.id_publisher})"

class Shop(Base):
    __tablename__ = 'shop'
    id = Column(Integer, primary_key=True)
    name = Column(String(length=100), unique=True)

    def __repr__(self):
        return f"Shop(id={self.id}, name='{self.name}')"

class Stock(Base):
    __tablename__ = 'stock'
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey('book.id'), nullable=False)
    shop_id = Column(Integer, ForeignKey('shop.id'), nullable=False)
    count = Column(Integer, default=0)
    book = relationship("Book", backref="stocks")
    shop = relationship("Shop", backref="stocks")

    def __repr__(self):
        return f"Stock(id={self.id}, book_id={self.id_book}, shop_id={self.id_shop}, count={self.count})"

class Sale(Base):
    __tablename__ = 'sale'
    id = Column(Integer, primary_key=True)
    price = Column(String(length=100), nullable=False)
    date_sale = Column(Date, nullable=False)
    stock_id = Column(Integer, ForeignKey('stock.id'), nullable=False)
    count = Column(Integer, default=0)
    stock = relationship("Stock", backref="sales")

    def __repr__(self):
        return f"Sale(id={self.id}, price={self.price}, date={self.date_sale}, stock_id={self.id_stock}, count={self.count})"

def create_tables():
    engine = create_engine(DatabaseConfig.get_dsn())
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    return engine
