import pandas as pd
from datetime import date
from dateutil.relativedelta import relativedelta

CURRENT_YEAR  = date.today().strftime('%Y')
CURRENT_YEAR_FOLDER = f'{CURRENT_YEAR} Data' # folder that holds the data for current year


# calculate total spendings in a particular month of a particular year
def calc_monthly_spendings(filename):
    df = pd.read_csv(f'{filename}')
    # even if datframe is empty, pandas will return 0. Calculations on an empty dataframe will not cause an error
    result = round(float(df['Amount'].sum()), 2) 
    return result


# calculates total spending for each month for the past number of months passed into the function
# returns a list of months and another list with the total spendings for each month
# returns to trends tab to display bar chart 
def get_spending_history(num_of_months):
    all_months = []
    today = date.today()
    for i in range(num_of_months):
        month = (today - relativedelta(months = i)).strftime('%B %Y') # gets this month and the previous 2 months
        
        # Only append months of the same year. 
        if month[-4::1] == str(CURRENT_YEAR):
            all_months.append(month)

    # extract only month name        
    all_months = [i.split(' ')[0] for i in all_months]
    all_months = all_months[::-1]
    result = []

    for month in all_months:
        amount = calc_monthly_spendings(f'{CURRENT_YEAR_FOLDER}/{month}/Transactions.csv')
        result.append(amount)

    return (all_months, result)


# calculates total spending for category user selected for each month for the past number of months passed into the function 
# returns a list of months and another list with the total spendings for each month
# returns to trends tab to display line graph  
def get_cat_history(cat, num_of_months):
    all_months = []
    today = date.today()
    for i in range(num_of_months):
        month = (today - relativedelta(months = i)).strftime('%B %Y')

        # Only append months of the same year. 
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
    get_spending_history()