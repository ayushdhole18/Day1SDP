#lib
import streamlit as st
import pandas as pd
import numpy as np

st.title("my first streamlit app")
st.write("hello students")
st.text("Lets Start")

#for input
name = st.text_input("Enter name:")
if st.button("Greet"):
    st.success(f"Hello,{name}!")

#charts
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)

#file upload
upload_file=st.file_uploader("upload a csv",type='csv')
if upload_file:
    df=pd.read_csv(upload_file)
st.dataframe(df)

#text and markdown formatting
st.header("this is a header")
st.subheader("this is subheader")
st.markdown("**Bold**,*Italic*,'code',[Link](https://streamlit.io)")
st.code("for i in range(5):print(i)",language="python")

#input widget in streamlit

st.text_input("what is you name?")
st.text_area("write something....")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("choose a range",0,100)
st.selectbox("select a fruit",["Apple","banana","Mango"])
st.multiselect("choose toppings",["cheese","Tomato","olives"])
st.radio("pick one",["option A","Option B"])
st.checkbox("i agree to the terms")

#conditional display

if st.checkbox("show Details"):
    st.info("here are more details...")



 #radio based view

option=st.radio("choose view",["show chart","show Table"])
if option =="show chart":
    st.write("chart would apper here")
else:
    st.write("table would apper here")


#forms in streamlit
with st.form("login_form"):
    username=st.text_input("username")
    password=st.text_input("password",type="password")
    submitted=st.form_submit_button("login")
    if submitted:
        st.success(f"Welcome,{username}!")

