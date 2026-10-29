import pandas as pd
from datetime import date

COLUMNS = ['Date', 'Note', 'Category', 'Amount']
CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Insurance', 'Investments', 'Others']
CURRENT_DAY = date.today().day
CURRENT_MONTH = date.today().strftime('%B')
CURRENT_YEAR  = date.today().strftime('%Y')
DATA_FOLDER = f'{CURRENT_YEAR} Data/{CURRENT_MONTH}'
TRANS_FILENAME = f'{DATA_FOLDER}/Transactions.csv'
BUDGET_FILENAME = f'{DATA_FOLDER}/Budget.txt'


# creates dataframe from data in Transactions.csv and filters it according to the filter user entered in transactions tab
# passes filtered dataframe to transactions tab in main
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

# deletes transactions the user checked in the data editor in transactions tab from Transactions.csv
def delete_transaction(transactions):
    df = pd.read_csv(TRANS_FILENAME)
    df = df.drop(index = transactions)
    df.to_csv(TRANS_FILENAME, index = False)
    return