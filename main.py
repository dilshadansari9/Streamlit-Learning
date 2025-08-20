# def main():
#     print("Hello from streamlit-learning!")


# if __name__ == "__main__":
#     main()

import streamlit as st

st.title("Hello from Streamlit + uv 🎉")
st.write("This is running on Python 3.13")
st.info("This is my new project")
st.info("This is my new project")
st.info("This is my new project")
st.info("This is my new project")
st.info("This is my new project")

name=st.selectbox("Select Operation: ",['Live Score','Add platyer','Remove Player','Most famous Player'])

st.write(f'you want information about {name}.')