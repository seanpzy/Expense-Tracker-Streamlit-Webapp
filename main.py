import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
from backend import add_expense

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 
          'July', 'August', 'September', 'October', 'November', 'December']

# Design the Main Page
st.title('Monthly Expense Tracker')

# Design the Spent this Month, Budget Left and Top Category metrics
col1, col2, col3 = st.columns(3)
col1.metric('Amount Spent', '$200', border = True)
col2.metric('Remaining Budget', '900', border = True)
col3.metric('Top Category', 'Food', border = True)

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
    pie_chart = px.pie(names = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Others'], 
                       values = [100, 50, 25, 200, 23, 67], title = 'By Category')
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
    add_amount = st.text_input('Amount', key = 'amount')
    selected_category = st.selectbox('Category', ['Food', 'Transport', 
                                                        'Clothing', 'Bills', 'Shopping', 'Others'], key = 'category')

    current_year = date.today().year
    selected_date = st.date_input('Date', min_value = date(current_year -1, 1, 1), 
                                        max_value = date(current_year, 12, 31), 
                                        value = date.today(), key = 'transaction_date')

    note = st.text_input('Note')

    add_expense_button = st.form_submit_button('Add Expense')

# Add an expense
if add_expense_button:
    formated_date = selected_date.strftime('%d %B')
    add_expense(formated_date, note, selected_category, add_amount)
    # print('Transaction successfully added')
    

st.sidebar.header('Filters')
st.sidebar.selectbox('Month', tuple(month for month in MONTHS), key = 'month')

# programme limited to only being able to display 2 years of monthly budget information
st.sidebar.selectbox('Year', (current_year, current_year-1), key = 'year') 



st.session_state