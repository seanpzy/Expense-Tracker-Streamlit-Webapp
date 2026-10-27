import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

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
tab1, tab2, tab3 = st.tabs(['Overview', 'Transactions', 'Trends'])

with tab1:
    st.write('Overview')

with tab2:
    st.write('Transactions')

with tab3:
    st.write('Trends')



# Design the Sidebar
st.sidebar.header('Add an expense')
with st.sidebar.form('Transaction'):
    add_amount = st.text_input('Amount', key = 'amount')
    selected_category = st.selectbox('Category', ['All', 'Food', 'Transport', 
                                                        'Clothing', 'Bills', 'Shopping', 'Others'], key = 'category')

    current_year = date.today().year
    selected_date = st.date_input('Date', min_value = date(current_year -1, 1, 1), 
                                        max_value = date(current_year, 12, 31), 
                                        value = date.today(), key = 'date')

    add_expense = st.form_submit_button('Add Expense')

if add_expense:
    print('Transaction successfully added')
    

st.sidebar.header('Filters')
st.sidebar.selectbox('Month', tuple(month for month in MONTHS), key = 'month')

# programme limited to only being able to display 2 years of monthly budget information
st.sidebar.selectbox('Year', (current_year, current_year-1), key = 'year') 



st.session_state