import pandas as pd
from datetime import date
import csv
import os
COLUMNS = ['Date', 'Note', 'Category', 'Amount']
CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Others']
CURRENT_MONTH = date.today().strftime('%B %Y')
CURRENT_YEAR  = date.today().year
TRANS_FILENAME = f'{CURRENT_MONTH}.csv'
BUDGET_FILENAME = f'{CURRENT_MONTH} Budget.txt'

def calc_monthly_spendings(month, year):
    df = pd.read_csv(f'{month} {year}.csv')
    # even if datframe is empty, pandas will return 0. Calculations on an empty dataframe will not cause an error
    result = round(float(df['Amount'].sum()), 2) 
    return result

def get_quarterly():
    months = []
    for i in range(3):
        try:
            months.append(date(date.today().year, date.today().month - i, date.today().day).strftime('%B'))

        except ValueError:
            break
    months = months[::-1]
    result = []

    for month in months:
        if not os.path.exists(f'{month} {date.today().year}.csv'):
            with open(f'{month} {date.today().year}.csv', 'w') as f1:
                csv_file = csv.writer(f1)
                csv_file.writerow(COLUMNS)

        if not os.path.exists(f'{month} {date.today().year} Budget.txt'):
            with open(BUDGET_FILENAME, 'w') as f2:
             f2.write('0.0')

        amount = calc_monthly_spendings(month, date.today().year)
        result.append(amount)

    return (months, result)



        





if __name__ == '__main__':
    get_quarterly()