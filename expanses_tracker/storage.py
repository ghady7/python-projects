import sqlite3
import csv
from models import Expense

class SQLiteStorage:
    def __init__(self,db_name="expenses.db"):
        self.db_name=db_name
        self._create_table()

    def _create_table(self):
        with sqlite3.connect(self.db_name)as conn:
            cursor=conn.cursor()
            cursor.execute("""CREATE TABLE IF NOT EXISTS expenses(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           date TEXT NOT NULL,
                           category TEXT NOT NULL,
                           amount REAL NOT NULL CHECK(amount>0),
                           description TEXT)
                           """)
            conn.commit()

    def add_expense(self,expense):
        with sqlite3.connect(self.db_name)as conn:
            cursor=conn.cursor()

            params=(
                    expense.date,
                    expense.category,
                    expense.amount,
                    expense.description
                    )
            cursor.execute("INSERT INTO expenses(date,category,amount,description) VALUES(?,?,?,?)",params)
            conn.commit()

    def get_all_expenses(self):
        with sqlite3.connect(self.db_name)as conn:
            cursor=conn.cursor()
            cursor.execute("SELECT id,date,category,amount,description from expenses")
            rows=cursor.fetchall()
            expenses=[]
            for row in rows:
                expense=Expense(row[1],row[2],row[3],row[4],row[0])
                expenses.append(expense)
            return expenses
        
    def filter_expenses(self,start_date=None,end_date=None,category=None):
        with sqlite3.connect(self.db_name)as conn:
            cursor=conn.cursor()
            querry="SELECT id,date,category,amount,description FROM expenses where 1=1"
            params=[]
            if start_date:
                querry+=" AND date>=?"
                params.append(start_date)
            
            if end_date:
                querry+=" AND date<=?"
                params.append(end_date)
            
            if category:
                querry+=" AND category=?"
                params.append(category  )
            
            cursor.execute(querry,params)
            expenses=[]
            rows=cursor.fetchall()
            for row in rows:
                expense=Expense(row[1],row[2],row[3],row[4],row[0])
                expenses.append(expense)
            return expenses
        
    def delete_expense(self,expense_id):
        with sqlite3.connect(self.db_name)as conn:
            cursor=conn.cursor()
            cursor.execute("DELETE FROM expenses WHERE id=?",(expense_id,))
            conn.commit()

    def update_expense(self, expense):
        if not expense.id:
            raise ValueError("Expense must have an ID to be updated.")
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE expenses
                SET date = ?, category = ?, amount = ?, description = ?
                WHERE id = ?
            """, (expense.date, expense.category, expense.amount, expense.description, expense.id))
            conn.commit()

    def total_expenses(self, start_date=None, end_date=None, category=None):
        query = "SELECT SUM(amount) FROM expenses WHERE 1=1"
        params = []

        if start_date:
            query += " AND date >= ?"
            params.append(start_date)
        if end_date:
            query += " AND date <= ?"
            params.append(end_date)
        if category:
            query += " AND category = ?"
            params.append(category)

        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            result = cursor.fetchone()[0]
            return result if result else 0.0

    def export_to_csv(self, file_name="expenses_export.csv", start_date=None, end_date=None, category=None):

        expenses_to_export = self.filter_expenses(start_date=start_date, end_date=end_date, category=category)

        with open(file_name, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Date", "Category", "Amount", "Description"])
            for e in expenses_to_export:
                writer.writerow([e.id, e.date, e.category, e.amount, e.description])

        print(f"{len(expenses_to_export)} expenses exported to {file_name}")
