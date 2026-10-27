import pandas as pd
from datetime import date
import os
import csv

COLUMNS = ['Date', 'Note', 'Category', 'Amount']

def add_expense(transaction_date, note, category, amount):
    current_month = date.today().strftime('%B %Y')
    file_exists = os.path.exists(f'{current_month}.csv')

    with open(f'{current_month}.csv', 'a', newline = '') as f1:
        csv_file = csv.writer(f1)
        if not file_exists:
            csv_file.writerow(COLUMNS)

        csv_file.writerow([transaction_date, note, category, amount])
        # print('succesfully written')

if __name__ == '__main__':
    add_expense('27 Oct', 'Lunch', 'Food', '6.90')
    


    



