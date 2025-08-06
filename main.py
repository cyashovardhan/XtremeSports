# ONLINE SPORTS SOFTWARE - OPTIMIZED
import random, mysql.connector as mc
from tabulate import tabulate

class XtremeSports:
    def __init__(self):
        self.db = mc.connect(
            host="localhost",
            user="root",
            password="admin",
            database="xtreme"
        )
    
    # Admin Functions
    def add_product(self):
        cursor = self.db.cursor()
        cursor.execute("INSERT INTO products VALUES (%s,%s,%s,%s)",
            (input("Product ID:"), input("Name:"), 
             float(input("Price:")), input("Category:"))
        self.db.commit()
        print("✅ Product added!")

    # User Functions
    def place_order(self):
        # Order processing logic
        pass

if __name__ == "__main__":
    app = XtremeSports()
    app.run()
