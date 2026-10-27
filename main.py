import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
import backend

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 
          'July', 'August', 'September', 'October', 'November', 'December']

# Design the Main Page
st.title('Monthly Expense Tracker')
st.subheader(date.today().strftime('%B %Y'))

# Design the Spent this Month, Budget Left and Top Category metrics
col1, col2, col3 = st.columns(3)
amount_spent, top_category, remaining_budget = backend.display_metrics()

col1.metric('Amount Spent', f'${amount_spent:.2f}', border = True)
col2.metric('Remaining Budget', f'${remaining_budget:.2f}', border = True)
col3.metric('Top Category', f'{top_category}', border = True)

# Progress bar: Tracks how much of total budget has been used
st.subheader('Budget Usage')
total_budget = 1000
spent = 200
st.progress(spent / total_budget)

# Design Overview, Transactions and Trends tabs
overview, transactions, trends = st.tabs(['Overview', 'Transactions', 'Trends'])

with overview:
    # Display expenses by category in a pie chart under overview tab
    col4, col5 = st.columns(2)
    pie_chart = px.pie(names = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Others'], 
                       values = [100, 50, 25, 200, 23, 67, 19], title = 'By Category')
    col4.plotly_chart(pie_chart)

    bar_chart = px.bar(title = 'Daily Spending', x = [25, 26, 27, 28, 29, 30, 31], 
                       y = [30, 12, 45, 25, 67, 11, 100], 
                       labels = {'x' : 'Date', 'y' : 'Amount Spent($)'})
    col5.plotly_chart(bar_chart)


with transactions:
    st.write('Transactions')

with trends:
    st.write('Trends')



# Design the Sidebar
st.sidebar.header('Add an expense')
with st.sidebar.form('Transaction'):
    add_amount = st.number_input('Amount', min_value = 0.01, step = 0.01, key = 'amount')
    selected_category = st.selectbox('Category', ['Food', 'Transport', 
                                                        'Clothing', 'Bills', 'Shopping', 'Groceries', 'Others'], 
                                                        key = 'category')

    current_year = date.today().year
    selected_date = st.date_input('Date', min_value = date(current_year, date.today().month, 1), 
                                        max_value = date(current_year, 12, 31), 
                                        value = date.today(), key = 'transaction_date')

    note = st.text_input('Note')

    add_expense_button = st.form_submit_button('Add Expense')

# Add an expense
if add_expense_button:
    formated_date = selected_date.strftime('%d %B')
    backend.add_expense(formated_date, note, selected_category, float(add_amount))
    st.rerun() # refresh the webpage
    # print('Transaction successfully added')

# Change budget
st.sidebar.header('Monthly Budget')
current_budget = backend.get_budget()
new_budget = st.sidebar.text_input('', value = f'{current_budget}', key = 'new_budget')
if new_budget:
    backend.change_budget(new_budget)
    

# Filter by month or year
st.sidebar.header('Filters')
st.sidebar.selectbox('Month', tuple(month for month in MONTHS), key = 'month')

# programme limited to only being able to display 2 years of monthly budget information
st.sidebar.selectbox('Year', (current_year, current_year-1), key = 'year') 



st.session_state