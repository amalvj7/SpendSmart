from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from typing import List
from datetime import date
import db_helper



class Expense(BaseModel):
    amount : int 
    category : str 
    notes : str

class Date_Range(BaseModel):
    start_date : date
    end_date : date

app = FastAPI()



@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expense(expense_date : date):
    expense_response = db_helper.fetch_expenses_for_date(expense_date)

    if expense_response is None:
        raise HTTPException(status_code=500, detail="Failed to retrieve expenses from the database")
    
    # Convert database tuples to Expense objects
    expenses = []
    for row in expense_response:
        
        expense = Expense(
            amount=row[2],  # amount column
            category=row[3],  # category column
            notes=row[4]     # notes column
        )
        expenses.append(expense)
    
    return expenses




@app.post("/expenses/{expense_date}")
def add_or_update_item(expense_date : date , expenses : List[Expense]):
    db_helper.delete_expenses_for_date(expense_date )
    for expense in expenses:
        db_helper.insert_expense(expense_date , expense.amount , expense.category , expense.notes)

        return {"message": "Expenses updated successfully"}
    
@app.post("/analytics/")
def get_summary(date_range : Date_Range):
    data  = db_helper.fetch_expense_summary(date_range.start_date , date_range.end_date)

    if not data:
        raise HTTPException(f"summary for the expenses dated from {date_range.start_date} to {date_range.end_date} cant able to fetched")
    
    total  = sum([row['total'] for row in data])

    break_dowm = {}
    for row in data:
        percentage  = (row['total'] / total)*100 if total != 0 else 0
        break_dowm[row['category']] = {
            'total' : row['total'],
            'percentage' : percentage
        }

    return break_dowm



@app.get("/monthly_summary/")
def get_analytics():
    monthly_summary = db_helper.fetch_monthly_expense_summary()
    if monthly_summary is None:
        raise HTTPException(status_code=500, detail="Failed to retrieve monthly expense summary from the database.")

    return monthly_summary