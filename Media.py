import streamlit as st 

choice=st.sidebar.selectbox('Select the media',['Image','Audio','Video','Exported','Widgets'])

if choice=='Image':
    st.header("This is page of media Content in streamlit. ")
    st.write("This is streamlit Image.")
    st.image('Streamlit image.jpg')

elif choice=='Audio':
    st.header("This is page of media Content in streamlit. ")
    st.audio('D:/Streamlit learning/doremon.mp3')

elif choice=='Video':
    st.header("This is page of media Content in streamlit. ")
    st.video('D:/Streamlit learning/Stremlit plot.mp4')

elif choice=='Exported':
    st.header("This is page of media Content in streamlit. ")
    st.video("https://youtu.be/cUmUOb7j3dc?list=RDMMcUmUOb7j3dc")

elif choice=='Widgets':
    st.header("This is page for the Widgets.")

