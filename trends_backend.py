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

# calculate total spendings in a particular month of a particular year
def calc_monthly_spendings(month, year):
    df = pd.read_csv(f'{month} {year}.csv')
    # even if datframe is empty, pandas will return 0. Calculations on an empty dataframe will not cause an error
    result = round(float(df['Amount'].sum()), 2) 
    return result

# calculates total spending for each month for 3 months
# returns 2 lists: 
# 1 containing this month and the previous 2 months, and another list with their corresponding total spendings for each month
def get_quarterly():
    months = []
    for i in range(3):
        try:
            months.append(date(date.today().year, date.today().month - i, date.today().day).strftime('%B'))

        # handles error if we get a negative number when subtracting from the month. e.g January subtract 1
        except ValueError:
            break

    # reverse order so latest month shows up as the last item in the list, allowing it to be displayed as the right most barchart in trends tab
    months = months[::-1]
    result = []

    for month in months:
        # check if transactions and budget files exist for that particular month
        # creates them if they do not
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