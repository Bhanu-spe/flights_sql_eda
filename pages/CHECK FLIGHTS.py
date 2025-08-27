import pandas as pd
import streamlit as st
from DB_HELPER import DB

db=DB()

col1,col2,col3 = st.columns(3)
city=db.fetch_city_names()

with col1:
    Source=st.selectbox('Source',sorted(city))
with col2:
    Dest=st.selectbox('Destination',sorted(city))
with col3:
    Date=st.date_input('Date')
    print(Date.day)

if st.button('Search'):
    data=db.fetch_flights(Date,Source,Dest)
    df=pd.DataFrame(data,columns=['Source','Destination','Airline','Route','Dep_Time','Price'])
    st.dataframe(df)

