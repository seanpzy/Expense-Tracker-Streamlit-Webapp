import pandas as pd
from datetime import date
import os
import csv

COLUMNS = ['Date', 'Note', 'Category', 'Amount']
CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Others']

def get_budget():
    current_month = date.today().strftime('%B %Y')
    
    # creates file if it does not exist
    if not os.path.exists(f'{current_month} Budget.txt'):
        with open(f'{current_month} Budget.txt', 'w') as f1:
            pass
        return 0.0
            
    # reads an existing budget file
    with open(f'{current_month} Budget.txt', 'r') as f1:
        content = f1.read()
        if content == '':
            return 0.0

        else:
            return float(content)

def change_budget(new_budget):
    current_month = date.today().strftime('%B %Y')
    with open(f'{current_month} Budget.txt', 'w') as f1:
        f1.write(new_budget)

    return

def add_expense(transaction_date, note, category, amount):
    current_month = date.today().strftime('%B %Y')
    file_exists = os.path.exists(f'{current_month}.csv')

    with open(f'{current_month}.csv', 'a', newline = '') as f1:
        csv_file = csv.writer(f1)
        if not file_exists:
            csv_file.writerow(COLUMNS)

        csv_file.writerow([transaction_date, note, category, amount])
        # print('succesfully written')

def display_metrics():
    try:
        current_month = date.today().strftime('%B %Y')
        df = pd.read_csv(f'{current_month}.csv')
        spendings = df['Amount'].sum()
        grouped_df = df.groupby('Category')['Amount'].sum()
        top_category = grouped_df.idxmax()
        remaining_budget = round(float(get_budget()) - float(spendings), 2)
        return (spendings, top_category, remaining_budget)

    except FileNotFoundError:
        return (0, 0, 0)

# Returns total spendings for each category
def category_spendings():
    try:
        current_month = date.today().strftime('%B %Y')
        df = pd.read_csv(f'{current_month}.csv')
        grouped_df = df.groupby('Category')['Amount'].sum()
        grouped_df = grouped_df.to_dict()
        labels = list(grouped_df.keys())
        data = list(grouped_df.values())
        return (labels, data)
    except FileNotFoundError:
        return [0] * len(CATEGORIES)

if __name__ == '__main__':
    category_spendings()
    


    



