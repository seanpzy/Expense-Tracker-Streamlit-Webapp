import pandas as pd
import csv
from pathlib import Path
from datetime import date
from dateutil.relativedelta import relativedelta


COLUMNS = ['Date', 'Note', 'Category', 'Amount']
CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Insurance', 'Investments', 'Others']
CURRENT_DAY = date.today().day
CURRENT_MONTH = date.today().strftime('%B')
CURRENT_YEAR  = date.today().year

CURRENT_YEAR_FOLDER = f'{CURRENT_YEAR} Data' # folder that holds the data for current year
CURRENT_MONTH_FOLDER = f'{CURRENT_YEAR} Data/{CURRENT_MONTH}'# folder that holds the data for the current month of the current year
TRANS_FILENAME = f'{CURRENT_MONTH_FOLDER}/Transactions.csv' # file containing transactions for the current month
BUDGET_FILENAME = f'{CURRENT_MONTH_FOLDER}/Budget.txt' # file containing budget for the current month


# calculate total spendings in a particular month of a particular year
def calc_monthly_spendings(filename):
    df = pd.read_csv(f'{filename}')
    # even if datframe is empty, pandas will return 0. Calculations on an empty dataframe will not cause an error
    result = round(float(df['Amount'].sum()), 2) 
    return result

# def calc_monthly_cat_spendings(month, cat):
#     df = pd.read_csv(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv')
#     result = df.loc[df['Category'] == cat]
#     result = round(float(result['Amount'].sum()), 2)
#     return result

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

    # extract only month name        
    all_months = [i.split(' ')[0] for i in all_months]
    all_months = all_months[::-1]
    result = []

    for month in all_months:
        if not Path(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv').is_file():
            # create folder for that month
            new_month_folder = Path(f'{CURRENT_YEAR} Data/{month}')
            new_month_folder.mkdir(parents = True, exist_ok = True) 

            # create transaction and budget files for that month
            # if transactions file did not exist, means budget file also did not
            with open(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv', 'w') as f1:
                csv_file = csv.writer(f1)
                csv_file.writerow(COLUMNS)

            with open(f'{CURRENT_YEAR_FOLDER}/{month}/Budget.txt', 'w') as f2:
                f2.write('0.0')    

        amount = calc_monthly_spendings(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv')
        result.append(amount)

    return (all_months, result)

def get_semiannually():
    all_months = []
    today = date.today()
    for i in range(6):
        month = (today - relativedelta(months = i)).strftime('%B %Y')
        
        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    # extract only month name        
    all_months = [i.split(' ')[0] for i in all_months]
    all_months = all_months[::-1]
    result = []

    for month in all_months:
        if not Path(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv').is_file():
            # create folder for that month
            new_month_folder = Path(f'{CURRENT_YEAR} Data/{month}')
            new_month_folder.mkdir(parents = True, exist_ok = True) 

            # create transaction and budget files for that month
            # if transactions file did not exist, means budget file also did not
            with open(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv', 'w') as f1:
                csv_file = csv.writer(f1)
                csv_file.writerow(COLUMNS)

            with open(f'{CURRENT_YEAR_FOLDER}/{month}/Budget.txt', 'w') as f2:
                f2.write('0.0')    

        amount = calc_monthly_spendings(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv')
        result.append(amount)

    return (all_months, result)

def get_annually():
    all_months = []
    today = date.today()
    for i in range(12):
        month = (today - relativedelta(months = i)).strftime('%B %Y')
        
        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    # extract only month name        
    all_months = [i.split(' ')[0] for i in all_months]
    all_months = all_months[::-1]
    result = []

    for month in all_months:
        if not Path(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv').is_file():
            # create folder for that month
            new_month_folder = Path(f'{CURRENT_YEAR} Data/{month}')
            new_month_folder.mkdir(parents = True, exist_ok = True) 

            # create transaction and budget files for that month
            # if transactions file did not exist, means budget file also did not
            with open(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv', 'w') as f1:
                csv_file = csv.writer(f1)
                csv_file.writerow(COLUMNS)

            with open(f'{CURRENT_YEAR_FOLDER}/{month}/Budget.txt', 'w') as f2:
                f2.write('0.0')    

        amount = calc_monthly_spendings(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv')
        result.append(amount)

    return (all_months, result)

def get_quarterly_cat(cat):
    all_months = []
    today = date.today()
    for i in range(3):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    # extract only month name        
    all_months = [i.split(' ')[0] for i in all_months]
    all_months = all_months[::-1]
    result = []

    # get total amount spent on a particular category for that month
    for month in all_months:
        df = pd.read_csv(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv')
        amount = df.loc[df['Category'] == cat]['Amount'].sum()
        rounded_amount = round(float(amount), 2)
        result.append(rounded_amount)

    return (all_months, result)


def get_semiannual_cat(cat):
    all_months = []
    today = date.today()
    for i in range(6):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    # extract only month name        
    all_months = [i.split(' ')[0] for i in all_months]
    all_months = all_months[::-1]
    result = []

    # get total amount spent on a particular category for that month
    for month in all_months:
        df = pd.read_csv(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv')
        amount = df.loc[df['Category'] == cat]['Amount'].sum()
        rounded_amount = round(float(amount), 2)
        result.append(rounded_amount)

    return (all_months, result)
    

def get_annual_cat(cat):
    all_months = []
    today = date.today()
    for i in range(12):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. Previous year data will be converted to a PDF summary before being deleted at the start of a new year
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    # extract only month name        
    all_months = [i.split(' ')[0] for i in all_months]
    all_months = all_months[::-1]
    result = []

    # get total amount spent on a particular category for that month
    for month in all_months:
        df = pd.read_csv(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv')
        amount = df.loc[df['Category'] == cat]['Amount'].sum()
        rounded_amount = round(float(amount), 2)
        result.append(rounded_amount)

    return (all_months, result)

if __name__ == '__main__':
    get_quarterly()