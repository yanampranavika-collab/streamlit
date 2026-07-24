import streamlit as st
import pandas as pd
st.title("Employee Dashboard")
st.header("Employee Information")

 
 
data = {
    "Name":["Rahul","Amit","Priya"],
    "Salary":[100000,85000,90000]
}
 
df = pd.DataFrame(data)
 
st.dataframe(df)
 
 
if st.button("Click Here"):
    st.write("Button Clicked!")
 
 
name = st.text_input("Enter Your Name")
 
st.write("Hello", name)
 
 
course = st.selectbox(
    "Choose Course",
    ["Python","SQL","Power BI"]
)
 
 
age = st.slider("Select Age",18,60)
 
 
df = pd.DataFrame({
    "Month":["Jan","Feb","Mar","Apr"],
    "Sales":[120,150,180,200]
})
 
st.bar_chart(df.set_index("Month"))