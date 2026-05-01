#streamlit run filename.py
#file must be in route directory
#run on terminal streamlit run calculator.py and do not enter email just enter 
import streamlit as st

st.title("Simple Calculator")
# st.subheader ("Enter two numbers and select an operation")      #this is for subheading 
st.markdown("Enter two numbers and select an operation")         #this is a markdown just below the title

c1,c2 = st.columns(2)                         #this is how we arrange the first and second value in one line
fnum = c1.number_input("Enter the first number", value=0)        #if we use s1 or s2 in place of c1 c2
snum = c2.number_input("Enter the second number", value=0)   #fnum and snum show in different line two lines

options = ["Addition" , "Subtraction" , "Multiplication" , "Division"]
choice = st.radio("Select an Operation" , options)

button = st.button("Calculate")

result = 0 
if button:                                   #for whatever the choose to do 
    if choice == "Addition":
        result = fnum + snum
    if choice == "Subtraction":
        result = fnum - snum
    if choice == "Multiplication":
        result = fnum * snum
    if choice == "Division":
        result = fnum/snum            
st.success(f"Result: {result}")

st.snow()     #for snow fall
st.balloons()   #for ballon fall