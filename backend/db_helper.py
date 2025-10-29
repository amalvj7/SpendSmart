import mysql.connector
from contextlib import contextmanager

# Use package-relative import so this module works when imported as
# `backend.db_helper` (for tests and package usage)
from .logging_setup import set_up_log



logger = set_up_log("db_helper", "server.log")




@contextmanager
def get_db_connection(commit = False):
    connection  = mysql.connector.connect(
        host = "localhost",
        user  = "root" ,
        password  = "Mysql27@2002",
        database  = "expense_manager"
    )

    cursor  = connection.cursor()
    yield cursor

    if commit:
        connection.commit()

    cursor.close()
    connection.close()


def fetch_expenses_for_date(expense_date):
    logger.info(f"fetch_expenses_for_date called with {expense_date}")

    with get_db_connection() as cursor:
        query  = "SELECT * FROM expenses WHERE expense_date = %s"
        cursor.execute(query, (expense_date,))
        rows = cursor.fetchall()

        # Convert rows (tuples) to dicts using cursor column names so callers
        # get consistent dict objects (tests expect dict-like rows).
        try:
            col_names = cursor.column_names
            expenses = [dict(zip(col_names, row)) for row in rows]
        except Exception:
            # Fallback: return raw rows if column names are not available
            expenses = rows

        return expenses
    


def delete_expenses_for_date(expense_date):
    logger.info(f"delete_expenses_for_date called with {expense_date}")

    with get_db_connection(commit=True) as cursor:
        query = "DELETE FROM expenses WHERE expense_date = %s"
        cursor.execute(query, (expense_date,))

        print("data deleted")


def insert_expense(expense_date,amount ,  category , notes ):
    logger.info(f"insert_expense called with date: {expense_date}, amount: {amount}, category: {category}, notes: {notes}")

    with get_db_connection(commit=True) as cursor:
        query = "INSERT INTO expenses (expense_date,amount ,  category , notes) VALUES(%s , %s , %s , %s)"
        cursor.execute(query, (expense_date,amount ,  category , notes))
 
        print("inserted data sucessfully")

def fetch_expense_summary(start_date, end_date):
    logger.info(f"fetch_expense_summary called with start: {start_date} end: {end_date}")
    with get_db_connection() as cursor:
        cursor.execute(
            '''SELECT category, SUM(amount) as total 
               FROM expenses WHERE expense_date
               BETWEEN %s and %s  
               GROUP BY category;''',
            (start_date, end_date)
        )
        rows = cursor.fetchall()
        data = [{'category': row[0], 'total': row[1]} for row in rows]
        return data


def fetch_monthly_expense_summary():
    logger.info(f"fetch_expense_summary_by_months")

    with get_db_connection() as cursor:
        cursor.execute(
            '''SELECT month(expense_date) as expense_month, 
               monthname(expense_date) as month_name,
               sum(amount) as total FROM expenses
               GROUP BY expense_month, month_name;
            '''
        )
        data = cursor.fetchall()
        return data


if __name__ == '__main__':
    data = fetch_monthly_expense_summary()
    print(data)