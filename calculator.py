import streamlit as st

st.title("Simple Calculater") 

a=st.number_input("Enter first number")
b=st.number_input("Enter second number")
c=st.selectbox("select the opration",["add","sub","mul","div","mod","pow"])
if st.button("calculate"):
    if c=="add":
       st.write(f"Addition of two numbers is {a+b}")
    elif c=="sub":
       st.write(f"subtraction of two numbers is {a-b}")
    elif c=="mul":
       st.write(f"multiplication of two numbers is {a*b}")
    elif c=="div":
       st.write(f"division of two numbers is {a/b}")
    elif c=="mod":
       st.write(f"modulus of two numbers is {a%b}")
    elif c=="pow":
       st.write(f"power of two numbers is {a**b}")
    st.balloons()

