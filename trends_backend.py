import pandas as pd
from datetime import date
from dateutil.relativedelta import relativedelta
import csv
import os

COLUMNS = ['Date', 'Note', 'Category', 'Amount']
CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Others']
CURRENT_DAY = date.today().day
CURRENT_MONTH = date.today().strftime('%B %Y')
CURRENT_YEAR  = date.today().year


# calculate total spendings in a particular month of a particular year
def calc_monthly_spendings(filename):
    df = pd.read_csv(f'{filename}.csv')
    # even if datframe is empty, pandas will return 0. Calculations on an empty dataframe will not cause an error
    result = round(float(df['Amount'].sum()), 2) 
    return result

def calc_monthly_cat_spendings(month, year, cat):
    df = pd.read_csv(f'{month} {year}.csv')
    result = df.loc[df['Category'] == cat]
    result = round(float(result['Amount'].sum()), 2)
    return result

# calculates total spending for each month for 3 months
# returns 2 lists: 
# 1 containing this month and the previous 2 months, and another list with their corresponding total spendings for each month
def get_quarterly():
    all_months = []
    today = date.today()
    for i in range(3):
        month = (today - relativedelta(months = i)).strftime('%B %Y')
        
        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    all_months = all_months[::-1]
    result = []

    for month in all_months:
        if not os.path.exists(f'{month}.csv'):
            with open(f'{month}.csv', 'w') as f1:
                csv_file = csv.writer(f1)
                csv_file.writerow(COLUMNS)

        if not os.path.exists(f'{month} Budget.txt'):
            with open(f'{month} Budget.txt', 'w') as f2:
                f2.write('0.0')

        amount = calc_monthly_spendings(month)
        result.append(amount)

    new_months = [i.split(' ')[0] for i in all_months]
    return (new_months, result)

def get_semiannually():
    all_months = []
    today = date.today()
    for i in range(6):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    all_months = all_months[::-1]
    
    result = []

    for month in all_months:
        if not os.path.exists(f'{month}.csv'):
            with open(f'{month}.csv', 'w') as f1:
                csv_file = csv.writer(f1)
                csv_file.writerow(COLUMNS)

        if not os.path.exists(f'{month} Budget.txt'):
            with open(f'{month} Budget.txt', 'w') as f2:
                f2.write('0.0')

        amount = calc_monthly_spendings(month)
        result.append(amount)

    new_months = [i.split(' ')[0] for i in all_months]
    return (new_months, result)

def get_annually():
    all_months = []
    today = date.today()
    for i in range(12):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    all_months = all_months[::-1]
    
    result = []

    for month in all_months:
        if not os.path.exists(f'{month}.csv'):
            with open(f'{month}.csv', 'w') as f1:
                csv_file = csv.writer(f1)
                csv_file.writerow(COLUMNS)

        if not os.path.exists(f'{month} Budget.txt'):
            with open(f'{month} Budget.txt', 'w') as f2:
                f2.write('0.0')

        amount = calc_monthly_spendings(month)
        result.append(amount)

    # extracts only the month name from each item in all_months
    new_months = [i.split(' ')[0] for i in all_months]
    return (new_months, result)

def get_quarterly_cat(cat):
    all_months = []
    today = date.today()
    for i in range(3):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    all_months = all_months[::-1]
    result = []

    # get total amount spent on a particular category for that month
    for month in all_months:
        df = pd.read_csv(f'{month}.csv')
        amount = df.loc[df['Category'] == cat]['Amount'].sum()
        rounded_amount = round(float(amount), 2)
        result.append(rounded_amount)

    new_months = [i.split(' ')[0] for i in all_months]
    return (new_months, result)


def get_semiannual_cat(cat):
    all_months = []
    today = date.today()
    for i in range(6):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    all_months = all_months[::-1]
    result = []

    # get total amount spent on a particular category for that month
    for month in all_months:
        df = pd.read_csv(f'{month}.csv')
        amount = df.loc[df['Category'] == cat]['Amount'].sum()
        rounded_amount = round(float(amount), 2)
        result.append(rounded_amount)

    new_months = [i.split(' ')[0] for i in all_months]
    return (new_months, result)
    

def get_annual_cat(cat):
    all_months = []
    today = date.today()
    for i in range(12):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    all_months = all_months[::-1]
    result = []

    # get total amount spent on a particular category for that month
    for month in all_months:
        df = pd.read_csv(f'{month}.csv')
        amount = df.loc[df['Category'] == cat]['Amount'].sum()
        rounded_amount = round(float(amount), 2)
        result.append(rounded_amount)

    new_months = [i.split(' ')[0] for i in all_months]
    return (new_months, result)


if __name__ == '__main__':
    get_quarterly()