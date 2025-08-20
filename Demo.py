import streamlit as st 
import pandas as pd
import numpy as np
from streamlit_option_menu import option_menu 

st.title("This is title.")
st.header("This is header.")

st.subheader("This is subheader.")
st.text("THis is text.")

# st.markdown(
#     """ 
#     # H1 tag
#     ## H2 tag
#     ### H3 tag 

#     :sunglasses: <br>
#     :smile: <br>
#     :cry: <br>
#     :cricket: <br>
#     **Bold**
#     _italic_
#     1. First item
#     2. Second item 
#     3. Third item
#     `code`
#     ![alt text](CERtificate.jpg) 
#     """
# ,True)


st.write(1,2,3,4,5)

st.write("These are the numbers: ",[1,2,3,4,5])

st.write("This is a header. ")

st.write("## This is header with #. ") 
page = st.sidebar.selectbox("Navigate", ["⚡ Live Matches", "📊 Player Stats", "🔍 Analytics", "🛠️ Admin"])
# page = st.sidebar.selectbox("Navigate", ["⚡ Live Matches", "📊 Player Stats", "🔍 Analytics", "🛠️ Admin"])

dic={
    'name':'Dilshad Ansari',
    'age':24,
    'place':'Mumbai'
}

st.write(dic.keys())


# THis is the code for bottom navigation bar 
st.write("now making bottm navigation bar")

with st.container():
    selected=option_menu(
        menu_title="Bottom Bar",
        options=['Home','About','Search','Person'],
        menu_icon='cast',
        icons=['house','person','search','person'],
        default_index=0,
        orientation="horizontal",
            styles={
                "container": {"padding": "0!important", "background-color": "grey"},
                "icon": {"color": "white", "font-size": "25px"},
                "nav-link": {"font-size": "16px", "text-align": "left", "margin":"0px", "--hover-color": "blue"},
                "nav-link-selected": {"background-color": "black"},
            }
    )

if selected=='Home':
    st.write("This is hoem tab.")
elif selected=='About':
    st.write("This is about section.")
elif selected=='Search':
    st.write('This is Search Bar.')
else:
    st.write('This is you id.') 

# Data Representation 

df=pd.read_csv('Titanic-Dataset.csv')
# st.write(df)
st.dataframe(df)


# st.table(df)


data={
    "user_id": 12345,
    "user_info": {
        "name": "Alice",
        "email": "alice@example.com",
        "age": 29
    },
    "purchases": [
        {
            "item_id": "A001",
            "item_name": "Laptop",
            "price": 1200.99,
            "quantity": 1
        },
        {
            "item_id": "B002",
            "item_name": "Mouse",
            "price": 25.50,
            "quantity": 2
        }
    ],
    "timestamp": "2024-08-11T15:30:00Z"
}

st.json(data,expanded=False)
st.metric('My Stock',value=83,delta="20")
st.metric('My Stock',value=83,delta="-20")
st.metric('My Stock',value=83,delta="20",delta_color='off')

