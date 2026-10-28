import pandas as pd
from datetime import date
import os
import csv
COLUMNS = ['Date', 'Note', 'Category', 'Amount']
CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Others']
CURRENT_MONTH = date.today().strftime('%B %Y')
TRANS_FILENAME = f'{CURRENT_MONTH}.csv'
BUDGET_FILENAME = f'{CURRENT_MONTH} Budget.txt'

def change_filters(notes, cat, newest):
    df = pd.read_csv(TRANS_FILENAME)
    if cat != 'All categories':
        df = df.loc[df['Category'] == cat]

    if notes != '':
     df = df.loc[df['Note'].str.contains(notes, case = False)]

    if newest == 'Newest first':
        df = df.sort_values(by = 'Date', ascending = False)

    else:
        df = df.sort_values(by = 'Date', ascending = True)

    return df
        
def delete_transaction(transactions):
    df = pd.read_csv(TRANS_FILENAME)
    df = df.drop(index = transactions)
    df.to_csv(TRANS_FILENAME, index = False)
    return