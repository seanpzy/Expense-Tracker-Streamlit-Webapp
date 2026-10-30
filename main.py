import streamlit as st
import plotly.express as px
from datetime import date

# own files
import overview_backend as ob
import transactions_backend as tb
import trends_backend as trendsb


CATEGORIES = ['Food', 'Transport', 'Clothing', 'Bills', 'Shopping', 'Groceries', 'Insurance', 'Investments', 'Others']

# delete checked transactions in the data editor under transactions tab
def delete_from_table(df):
    positions = list(st.session_state['trans_data_editor']['edited_rows'].keys())
    index_to_delete = []
    for position in positions:
        index_to_delete.append(df.index[position]) # gets the actual index label for each the item in the position in dataframe
    tb.delete_transaction(index_to_delete)
    return
# positions are the actual positioning of the items in the table and are hidden
# hence they do not correspond to the actual index label of the row in the data frame    


# Main Page
st.title('Monthly Expense Tracker')
st.subheader(date.today().strftime('%B %Y'))


# Design the Spent this Month, Budget Left and Top Category metrics
col1, col2, col3 = st.columns(3)
amount_spent, top_category, remaining_budget = ob.display_metrics()

col1.metric('Amount Spent', f'${amount_spent:.2f}', border = True) #:.2f ensures 2 decimal places rendered in an f string
col2.metric('Remaining Budget', f'${remaining_budget:.2f}', border = True)
col3.metric('Top Category', f'{top_category}', border = True)


# Progress bar: Tracks how much of total budget has been used
try:
    total_budget = ob.get_budget()
    spent = ob.display_metrics()[0]
    st.progress(value = (spent / total_budget), text = f'{((spent / total_budget)*100):.1f}% of budget used')

# handles error when value of total_budget is 0. Happens when user loads programme for the first time or user has not enetered a budget before
except ZeroDivisionError:
    st.progress(value = 0, text = f'0% of budget used')

# handles error when spent > total_budget. st progress bar only accepts values between 0 and 1
except ValueError:
    st.progress(value = 100, text = f'100% of budget used. Warning: Budget has been fully used or exceeded!')


# Design Overview, Transactions and Trends tabs
overview, transactions, trends = st.tabs(['Overview', 'Transactions', 'Trends'])


# Overview tab
with overview:
    # Display expenses by category in a pie chart and expenses in the past 7 days in a bar chart
    col4, col5 = st.columns(2)

    # pie chart
    labels, data = ob.category_spendings()
    pie_chart = px.pie(names = labels, 
                       values = data, title = 'By Category')
    col4.plotly_chart(pie_chart)

    # bar chart
    bar_chart_data = ob.daily_spendings()
    bar_chart = px.bar(title = 'Daily Spending', x = [day for day in list(bar_chart_data.keys())], 
                       y = [amount for amount in list(bar_chart_data.values())], 
                       labels = {'x' : 'Date', 'y' : 'Amount Spent($)'})
    col5.plotly_chart(bar_chart)

    # Add table (data frame) showing transactions for the month
    st.subheader('Transactions')
    df = ob.sorted_transactions()
    st.dataframe(df, use_container_width = True, hide_index = True)


# Transactions tab
with transactions:
    # create form to apply filters on the transactions
    with st.form('Filters', border = False):
        col6, col7, col8 = st.columns(3)

        # add text input to filter by Notes
        with col6:
            search_bar = st.text_input('', placeholder = 'Search notes', key = 'search')

        # add selectbox to filter by Category
        with col7:
            cat_filter = st.selectbox('', tuple(['All categories'] + CATEGORIES), key = 'filter_category')

        # add select box to filter by date
        with col8:
            sort_by = st.selectbox('', ('Newest first', 'Oldest first'), key = 'filter_newest')
            apply = st.form_submit_button('Apply filters')


    # Display transactions in a data editor . Allows for checkboxes to be added. Default values are the default dataframe values
    st.subheader('Transactions')
    df = tb.change_filters(search_bar, cat_filter, sort_by)
    st.write(f'{df.shape[0]} expenses . total ${df['Amount'].sum():.2f}')

    df['Selected'] = False # Create new 'Selected' column for df, set all values to False

    df = df[['Selected', 'Date', 'Note', 'Category', 'Amount']] # rearrange columns so Selected is leftmost column

    # Converts dataframe into a streamlit data editor. 
    # Transforms the Selected column into checkboxes
    # disabled means these columns cannot be edited. Only Selected column can be edited i.e checkboxes for user to select
    edited_df = st.data_editor(df, num_rows = 'fixed', 
                        column_config = {'Selected': st.column_config.CheckboxColumn('Selected', default = False)}, 
                        hide_index = False, disabled = ['Date', 'Note', 'Category', 'Amount'], key = 'trans_data_editor')

    # Add Delete selected button to delete selected transactions
    col9 = st.columns(1)[0] #st.columns returns 2 things

    with col9:
        delete = st.button(label = 'Delete Selected Transactions', on_click = delete_from_table, args = (df,))

# Trends tab
with trends:
    # Create 3 tabs to display expenses for the past 3 months, 6 months and 12 months of the current year
    # Each tab displays a bar graph comparing expenses over the months and a line graph comparing expenses by category over the mnths
    quarterly, semiannually, anually = st.tabs(['3 Months', '6 Months', '12 Months'])

    # Create 3 months tab
    with quarterly:

        # bar graph
        months, values = trendsb.get_spending_history(3)
        bar = px.bar(title = 'Quarterly', x = months, y = values, labels = {'x': 'Month', 'y': 'Amount ($)'})
        st.plotly_chart(bar)

        # select box to select category
        cat_select = st.selectbox(label = 'Filter by Category', key = 'cat_select_quarter', options = CATEGORIES, width = 300)

        # line graph
        x_axis, y_axis = trendsb.get_cat_history(cat_select, 3)
        line = px.line(title = f'{cat_select}', x = x_axis, y = y_axis, labels = {'x':'Month', 'y':'Amount ($)'})
        st.plotly_chart(line)

    # create 6 months tab
    with semiannually:

        # bar graph
        months, values = trendsb.get_spending_history(6)
        bar = px.bar(title = 'Semiannually', x = months, y = values, labels = {'x': 'Month', 'y': 'Amount ($)'})
        st.plotly_chart(bar)

        # select box to select category
        cat_select = st.selectbox(label = 'Filter by Category', key = 'cat_select_semi', options = CATEGORIES, width = 300)

        # line graph
        x_axis, y_axis = trendsb.get_cat_history(cat_select, 6)
        line = px.line(title = f'{cat_select}', x = x_axis, y = y_axis, labels = {'x':'Month', 'y':'Amount ($)'})
        st.plotly_chart(line)

    # create 12 month tab
    with anually:

        #bar graph
        months, values = trendsb.get_spending_history(12)
        bar = px.bar(title = 'Annually', x = months, y = values, labels = {'x': 'Month', 'y': 'Amount ($)'})
        st.plotly_chart(bar)

        # select box to select category 
        cat_select = st.selectbox(label = 'Filter by Category', key = 'cat_select_annual', options = CATEGORIES, width = 300)

        # line graph
        x_axis, y_axis = trendsb.get_cat_history(cat_select, 12)
        line = px.line(title = f'{cat_select}', x = x_axis, y = y_axis, labels = {'x':'Month', 'y':'Amount ($)'})
        st.plotly_chart(line)


# Sidebar
st.sidebar.header('Add an expense')

# create form to add an expense
with st.sidebar.form('Transaction', clear_on_submit = True):
    # number input to add an expense amount
    add_amount = st.number_input('Amount', min_value = 0.01, step = 0.01, key = 'amount')

    # select box to select category
    selected_category = st.selectbox('Category', CATEGORIES, key = 'category')

    # select date of expense
    current_year = date.today().year
    selected_date = st.date_input('Date', min_value = date(current_year, date.today().month, 1), 
                                        max_value = date(current_year, date.today().month, 31), 
                                        value = date.today(), key = 'transaction_date')
    
    # text input to add a note about the expense
    note = st.text_input('Note')

    # create add expense button
    add_expense_button = st.form_submit_button('Add Expense')

# Add an expense when add expense button is clicked
if add_expense_button:
    formated_date = selected_date.strftime('%d %b')
    ob.add_expense(formated_date, note, selected_category, float(add_amount))
    st.rerun() # refresh the webpage
    # print('Transaction successfully added')

# Change budget
st.sidebar.header('Set Monthly Budget')
current_budget = ob.get_budget()

new_budget = st.sidebar.number_input(f'Current budget: ${current_budget}', value = current_budget, 
                                     min_value = 0.00, step = 0.01, key = 'new_budget')
if float(new_budget) != current_budget:
    ob.change_budget(str(new_budget))
    st.rerun()

    
#st.session_state