import pandas as pd
from datetime import date
import os
import csv

COLUMNS = ['Date', 'Note', 'Category', 'Amount']
CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Others']
CURRENT_MONTH = date.today().strftime('%B %Y')
TRANS_FILENAME = f'{CURRENT_MONTH}.csv'
BUDGET_FILENAME = f'{CURRENT_MONTH} Budget.txt'

if not os.path.exists(TRANS_FILENAME):
    with open(TRANS_FILENAME, 'w') as f1:
        csv_file = csv.writer(f1)
        csv_file.writerow(COLUMNS)

if not os.path.exists(BUDGET_FILENAME):
    with open(BUDGET_FILENAME, 'w') as f2:
        f2.write('0.0')

def get_budget():
    with open(BUDGET_FILENAME, 'r') as f1:
        content = f1.read()
        if content == '0.0':
            return 0.0

        else:
            return float(content)

def change_budget(new_budget):
    with open(BUDGET_FILENAME, 'w') as f1:
        f1.write(new_budget)

    return

def add_expense(transaction_date, note, category, amount):
    with open(TRANS_FILENAME, 'a', newline = '') as f3:
        csv_file = csv.writer(f3)
        csv_file.writerow([transaction_date, note, category, amount])
        # print('succesfully written')

def display_metrics():
    df = pd.read_csv(TRANS_FILENAME)
    if df.empty:
        return (0, 0, 0)
    spendings = df['Amount'].sum()
    grouped_df = df.groupby('Category')['Amount'].sum()
    top_category = grouped_df.idxmax()
    remaining_budget = round(float(get_budget()) - float(spendings), 2)
    return (float(spendings), top_category, remaining_budget)

# Returns total spendings for each category
def category_spendings():
    df = pd.read_csv(TRANS_FILENAME)
    if df.empty:
        return ([''], [0])
    grouped_df = df.groupby('Category')['Amount'].sum()
    grouped_df = grouped_df.to_dict()
    labels = list(grouped_df.keys())
    data = list(grouped_df.values())
    return (labels, data)
    

def daily_spendings():
    df = pd.read_csv(TRANS_FILENAME)
    if df.empty:
        return {'0' : 0} # plotly charts do not accept empty values for x and y axis
    grouped_df = df.groupby('Date')['Amount'].sum()
    new_dict = grouped_df[-7::1].to_dict()
    return new_dict
    
def sorted_transactions():
    df = pd.read_csv(TRANS_FILENAME)
    sorted_df = df.sort_values(by = 'Date', ascending = False)
    return sorted_df




if __name__ == '__main__':
    category_spendings()
    


    



