from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float
)
from sqlalchemy.orm import (
    declarative_base,
    sessionmaker
)

app = FastAPI()

engine = create_engine(
    "sqlite:///expense.db"
)

Base = declarative_base()

Session = sessionmaker(
    bind=engine
)

db = Session()


class Expense(Base):

    __tablename__ = "expenses"

    id = Column(
        Integer,
        primary_key=True
    )

    title = Column(
        String
    )

    category = Column(
        String
    )

    amount = Column(
        Float
    )


Base.metadata.create_all(
    bind=engine
)


class ExpenseData(BaseModel):

    title: str
    category: str
    amount: float


@app.post("/expense")
def create_expense(data: ExpenseData):

    expense = Expense(
        title=data.title,
        category=data.category,
        amount=data.amount
    )

    db.add(expense)
    db.commit()

    return {
        "message": "Expense Added"
    }


@app.get("/expenses")
def read_expenses():

    data = db.query(
        Expense
    ).all()

    return data


@app.put("/expense/{id}")
def update_expense(
    id: int,
    data: ExpenseData
):

    expense = db.query(
        Expense
    ).filter(
        Expense.id == id
    ).first()

    if expense:

        expense.title = data.title
        expense.category = data.category
        expense.amount = data.amount

        db.commit()

        return {
            "message": "Expense Updated"
        }

    return {
        "message": "Expense Not Found"
    }


@app.delete("/expense/{id}")
def delete_expense(id: int):

    expense = db.query(
        Expense
    ).filter(
        Expense.id == id
    ).first()

    if expense:

        db.delete(expense)
        db.commit()

        return {
            "message": "Expense Deleted"
        }

    return {
        "message": "Expense Not Found"
    }