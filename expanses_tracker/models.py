class Expense:
    def __init__(self,date,category,amount,description,expense_id=None):
        if not isinstance(date,str) or not date.strip():
            raise ValueError("Date must be valid")
        if not isinstance(category,str) or not category.strip():
            raise ValueError("Category must be valid")
        if not isinstance(amount,(int,float)):
            raise TypeError("Amount must be a number")
        if amount<=0:
            raise TypeError("Amount Should be positive")
        if not isinstance(description,str):
            raise ValueError("Description must be valid")
        
        self.expense_id=expense_id
        self.date=date
        self.category=category
        self.amount=float(amount)
        self.description=description
        
        