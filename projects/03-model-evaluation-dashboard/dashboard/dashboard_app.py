
import streamlit as st
import pandas as pd
st.title("Model Metrics Dashboard")
df = pd.DataFrame({'metric':['accuracy','f1'],'value':[0.87,0.85]})
st.bar_chart(df.set_index('metric'))
