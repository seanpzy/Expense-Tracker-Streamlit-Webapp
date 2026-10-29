import pandas as pd
from datetime import date
from pathlib import Path
import csv

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
COLUMNS = ['Date', 'Note', 'Category', 'Amount']
CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Insurance', 'Investments', 'Others']
CURRENT_DAY = date.today().day
CURRENT_MONTH = date.today().strftime('%B')
CURRENT_YEAR  = date.today().strftime('%Y')
DATA_FOLDER = f'{CURRENT_YEAR} Data/{CURRENT_MONTH}'
TRANS_FILENAME = f'{DATA_FOLDER}/Transactions.csv'
BUDGET_FILENAME = f'{DATA_FOLDER}/Budget.txt'


# create all necessary folders and files when programme first starts

# create a new folder for every month within a folder for that year to hold the month's data
# parents = True means create the parent folder if it does not exist. exist_ok = True prevents error if folder already exists.
# Existing folder will not be overwritten
for month in MONTHS:
    new_month_folder = Path(f'{CURRENT_YEAR} Data/{month}')
    new_month_folder.mkdir(parents = True, exist_ok = True) 

    if not Path(f'{CURRENT_YEAR} Data/{month}/Transactions.csv').is_file():
        with open(f'{CURRENT_YEAR} Data/{month}/Transactions.csv', 'w') as f1:
            csv_file = csv.writer(f1)
            csv_file.writerow(COLUMNS)

    if not Path(f'{CURRENT_YEAR} Data/{month}/Budget.txt').is_file():
        with open(f'{CURRENT_YEAR} Data/{month}/Budget.txt', 'w') as f2:
            f2.write('0.0')


# gets budget from Budget.txt and returns the budget
def get_budget():
    with open(BUDGET_FILENAME, 'r') as f1:
        content = f1.read()
        if content == '0.0':
            return 0.0

        else:
            return float(content)


# writes new budget user entered in sidebar to Budget.txt
def change_budget(new_budget):
    with open(BUDGET_FILENAME, 'w') as f1:
        f1.write(new_budget)

    return


# writes expense user submitted to Transactions.txt
def add_expense(transaction_date, note, category, amount):
    with open(TRANS_FILENAME, 'a', newline = '') as f3:
        csv_file = csv.writer(f3)
        csv_file.writerow([transaction_date, note, category, amount])


# retrieves total amount spent, top category spent and calculates remaining budget from Transactions.txt
# passes it to overview tab in main to display 3 metrics
def display_metrics():
    df = pd.read_csv(TRANS_FILENAME)
    if df.empty:
        return (0, 0, 0)
    spendings = df['Amount'].sum()
    grouped_df = df.groupby('Category')['Amount'].sum()
    top_category = grouped_df.idxmax()
    remaining_budget = round(float(get_budget()) - float(spendings), 2)
    return (float(spendings), top_category, remaining_budget)


# calculates total spendings for each category
# passes it to overview tab in main to display the pie chart
def category_spendings():
    df = pd.read_csv(TRANS_FILENAME)
    if df.empty:
        return ([''], [0])
    grouped_df = df.groupby('Category')['Amount'].sum()
    grouped_df = grouped_df.to_dict()
    labels = list(grouped_df.keys())
    data = list(grouped_df.values())
    return (labels, data)
    

# calculates total spendings for each day for the last 7 days
# passes it to overview tab in main to display bar chart
def daily_spendings():
    df = pd.read_csv(TRANS_FILENAME)
    if df.empty:
        return {'0' : 0} # plotly charts do not accept empty values for x and y axis
    grouped_df = df.groupby('Date')['Amount'].sum()
    new_dict = grouped_df[-7::1].to_dict()
    return new_dict


# creates dataframe from data in Transactions.csv and sorts transactions in descending order
# returns it to overview tab in main to display datframe of transactions
def sorted_transactions():
    df = pd.read_csv(TRANS_FILENAME)
    sorted_df = df.sort_values(by = 'Date', ascending = False)
    return sorted_df


if __name__ == '__main__':
    category_spendings()
    


    



