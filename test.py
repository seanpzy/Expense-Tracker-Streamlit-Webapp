import streamlit as st
import plotly.express as px
import pandas as pd
from datetime import date

CURRENT_MONTH = date.today().strftime('%B %Y')
TRANS_FILENAME = f'{CURRENT_MONTH}.csv'

# d = {'0':0}

# bar = px.bar(title = 'Bar Chart', x = [day for day in list(d.keys())], y = [amount for amount in list(d.values())], 
#              labels = {'x' : 'test1', 'y' : 'test2'})
# st.plotly_chart(bar)


# df = pd.read_csv(TRANS_FILENAME)
# df['Selected'] = False
# df = df[['Selected', 'Date', 'Note', 'Category', 'Amount']]
# edited_df = st.data_editor(df, num_rows = 'fixed', 
#                            column_config = {'Selected': st.column_config.CheckboxColumn('Selected', default = False)},
#                            hide_index = True, key = 'data')

# index = list(st.session_state['data']['edited_rows'].keys())
# print(index)

# st.session_state
