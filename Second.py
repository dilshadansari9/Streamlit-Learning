import streamlit as st 

st.title("This is learning app")
st.header("THis is the header section")

if st.button("Enter your choice"):
    # st.write("Nice choice.")
    st.success("Your choice is nice.") 

var=st.checkbox('Python')
var=st.checkbox('CSS')
var=st.checkbox('JS')
var=st.checkbox('HTML')


if var: 
    st.success("Python is good for future.")

sl=st.selectbox("Select your fav player: ", ['Virat','Sachin','Gill','Siraj','Bumrah'])

st.write(f"You selected {sl}.")
radio_button=st.radio("This is radio Button: ",['Virat','Sachin','Gill','Siraj','Bumrah']) 

st.write(f"You selected {radio_button}.")
st.slider('This is a slider',0,5,3)

num_input=st.number_input("Enter a number: ",min_value=1,max_value=10,step=1)
st.write(f'Entered number is {num_input}.')

name=st.text_input('Enter your name: ')
if name:
    st.write(f'Welcome {name}.') 

dob=st.date_input("Enter your date of birth") 

if dob:
    st.write(f'My DOB is {dob}') 


st.markdown("**Markdown text**")