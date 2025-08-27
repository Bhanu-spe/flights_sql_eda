import  streamlit as st
import plotly.express as px
import pandas as pd

from DB_HELPER import DB

db=DB()
airlines=db.fetch_airlines()
df=pd.DataFrame(airlines,columns=['airlines'])
fig=px.pie(df,names='airlines',title='AIRLINES DISTRIBUTION')
st.plotly_chart(fig,use_container_width=True)

airport=db.busy_city()

df=pd.DataFrame(airport,columns=['airports','frequency'])
fig1=px.bar(df,x='airports',y='frequency',color='frequency',title='BUSIEST AIRPORTS')
st.plotly_chart(fig1,use_container_width=True)


all_air=db.all_airlines()
selected_air=st.selectbox('airlines',['all']+sorted(all_air))

if st.button('check chart'):
    airline =db.daily_airlines(selected_air)

    df=pd.DataFrame(airline,columns=['date','frequency'])
    fig2=px.line(df,x='date',y='frequency',color='frequency',title='DAILY AIRLINES')
    st.plotly_chart(fig2,use_container_width=True)
