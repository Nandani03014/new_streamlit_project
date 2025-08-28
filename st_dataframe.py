import streamlit as st
import plotly.express as px
import pandas as pd
students={
    "Name":["taran","nandani","zora","anny","pari"],
    "Age":[25,21,22,20,19],
    "City":["Los Angles","India","UK","Canada","Dubai"],
    "Total":[94,44,67,34,76]

}
df=pd.DataFrame(students)
st.dataframe(df)
fig=px.bar(df,x="Name",y="Total",color="City",text="Total",title="Student Total Marks")
st.plotly_chart(fig)