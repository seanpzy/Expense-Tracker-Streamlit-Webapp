import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
import backend
import transactions_backend as tb
import trends_backend as trendsb

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 
          'July', 'August', 'September', 'October', 'November', 'December']

CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Others']

# positions are the actual positioning of the items in the table and are hidden
# hence they do not correspond to the actual index label of the row in the data frame
def delete_from_table(df):
    positions = list(st.session_state['trans_data_editor']['edited_rows'].keys())
    index_to_delete = []
    for position in positions:
        index_to_delete.append(df.index[position]) # gets the actual index label for each the item in the position in dataframe
    tb.delete_transaction(index_to_delete)
    return
        

# Design the Main Page
st.title('Monthly Expense Tracker')
st.subheader(date.today().strftime('%B %Y'))

# Design the Spent this Month, Budget Left and Top Category metrics
col1, col2, col3 = st.columns(3)
amount_spent, top_category, remaining_budget = backend.display_metrics()

col1.metric('Amount Spent', f'${amount_spent:.2f}', border = True) #:.2f ensures 2 decimal places rendered in an f string
col2.metric('Remaining Budget', f'${remaining_budget:.2f}', border = True)
col3.metric('Top Category', f'{top_category}', border = True)

# Progress bar: Tracks how much of total budget has been used
total_budget = backend.get_budget()
spent = backend.display_metrics()[0]
st.progress(value = (spent / total_budget), text = f'{((spent / total_budget)*100):.1f}% of budget used')

# Design Overview, Transactions and Trends tabs
overview, transactions, trends = st.tabs(['Overview', 'Transactions', 'Trends'])

with overview:
    # Display expenses by category in a pie chart under overview tab
    col4, col5 = st.columns(2)

    labels, data = backend.category_spendings()
    pie_chart = px.pie(names = labels, 
                       values = data, title = 'By Category')
    col4.plotly_chart(pie_chart)

    bar_chart_data = backend.daily_spendings()
    bar_chart = px.bar(title = 'Daily Spending', x = [day for day in list(bar_chart_data.keys())], 
                       y = [amount for amount in list(bar_chart_data.values())], 
                       labels = {'x' : 'Date', 'y' : 'Amount Spent($)'})
    col5.plotly_chart(bar_chart)

    # Add table showing transactions for the month
    st.subheader('All Transactions')
    df = backend.sorted_transactions()
    st.dataframe(df, use_container_width = True, hide_index = True)


with transactions:
    with st.form('Filters', border = False):
        col6, col7, col8 = st.columns(3)

        with col6:
            search_bar = st.text_input('', placeholder = 'Search notes', key = 'search')

        with col7:
            cat_filter = st.selectbox('', tuple(['All categories'] + CATEGORIES), key = 'filter_category')

        with col8:
            sort_by = st.selectbox('', ('Newest first', 'Oldest first'), key = 'filter_newest')
            apply = st.form_submit_button('Apply filters')

    # Displays a data editor. Allows for checkboxes to be added. Default values are the default dataframe values
    st.subheader('Transactions')
    df = tb.change_filters(search_bar, cat_filter, sort_by)
    st.write(f'{df.shape[0]} expenses . total ${df['Amount'].sum():.2f}')

    df['Selected'] = False # Create new 'Selected' column for df, set all values to False

    df = df[['Selected', 'Date', 'Note', 'Category', 'Amount']] # rearrange columns so Selected is leftmost column
    edited_df = st.data_editor(df, num_rows = 'fixed', 
                        column_config = {'Selected': st.column_config.CheckboxColumn('Selected', default = False)}, # Transforms the Selected column into checkboxes
                        hide_index = False, key = 'trans_data_editor')

    # Add Delete selected button to delete selected transactions and a button to download transactions as PDF
    col9, col10, col11, col12 = st.columns(4)

    with col9:
        delete = st.button(label = 'Delete Selected Transactions', on_click = delete_from_table, args = (df,))

    with col12:
        download = st.button(label = 'Download as PDF')

with trends:
    quarterly, semiannually, anually = st.tabs(['3 Months', '6 Months', '12 Months'])

    with quarterly:
        months, values = trendsb.get_quarterly()
        bar = px.bar(title = 'Quarterly', x = months, y = values, labels = {'x': 'Month', 'y': 'Amount ($)'})
        st.plotly_chart(bar)

        cat_select = st.selectbox(label = 'Filter by Category', key = 'cat_select_quarter', options = CATEGORIES, width = 300)

        x_axis, y_axis = trendsb.get_quarterly_cat(cat_select)
        line = px.line(title = f'{cat_select}', x = x_axis, y = y_axis, labels = {'x':'Month', 'y':'Amount ($)'})
        st.plotly_chart(line)

    with semiannually:
        months, values = trendsb.get_semiannually()
        bar = px.bar(title = 'Semiannually', x = months, y = values, labels = {'x': 'Month', 'y': 'Amount ($)'})
        st.plotly_chart(bar)

        cat_select = st.selectbox(label = 'Filter by Category', key = 'cat_select_semi', options = CATEGORIES, width = 300)

        x_axis, y_axis = trendsb.get_semiannual_cat(cat_select)
        line = px.line(title = f'{cat_select}', x = x_axis, y = y_axis, labels = {'x':'Month', 'y':'Amount ($)'})
        st.plotly_chart(line)

    with anually:
        months, values = trendsb.get_annually()
        bar = px.bar(title = 'Annually', x = months, y = values, labels = {'x': 'Month', 'y': 'Amount ($)'})
        st.plotly_chart(bar)

        cat_select = st.selectbox(label = 'Filter by Category', key = 'cat_select_annual', options = CATEGORIES, width = 300)

        x_axis, y_axis = trendsb.get_annual_cat(cat_select)
        line = px.line(title = f'{cat_select}', x = x_axis, y = y_axis, labels = {'x':'Month', 'y':'Amount ($)'})
        st.plotly_chart(line)


# Design the Sidebar
st.sidebar.header('Add an expense')
with st.sidebar.form('Transaction', clear_on_submit = True):
    add_amount = st.number_input('Amount', min_value = 0.01, step = 0.01, key = 'amount')
    selected_category = st.selectbox('Category', CATEGORIES, key = 'category')

    current_year = date.today().year
    selected_date = st.date_input('Date', min_value = date(current_year, date.today().month, 1), 
                                        max_value = date(current_year, 12, 31), 
                                        value = date.today(), key = 'transaction_date')

    note = st.text_input('Note')

    add_expense_button = st.form_submit_button('Add Expense')

# Add an expense
if add_expense_button:
    formated_date = selected_date.strftime('%d %b')
    backend.add_expense(formated_date, note, selected_category, float(add_amount))
    st.rerun() # refresh the webpage
    # print('Transaction successfully added')

# Change budget
st.sidebar.header('Monthly Budget')
current_budget = backend.get_budget()
new_budget = st.sidebar.text_input('', value = f'{current_budget}', key = 'new_budget')
if float(new_budget) != current_budget:
    backend.change_budget(new_budget)
    st.rerun()
    

# Filter by month or year
st.sidebar.header('Filters')
st.sidebar.selectbox('Month', tuple(month for month in MONTHS), key = 'month')

# programme limited to only being able to display 2 years of monthly budget information
st.sidebar.selectbox('Year', (current_year, current_year-1), key = 'year') 



st.session_state