import streamlit as st 
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import altair as alt 

st.title("Plotting of data in Streamlit.") 
page=st.sidebar.selectbox("Select the Graph.",['Line Chart','Area Chart','Bar Chart','Subplots','Altair Chart','Graphviz','Map','Map with loc'])
data=pd.DataFrame(
    np.random.randn(100,3),
    columns=['A','B','C']

)
st.write(data)
# st.dataframe(data)
# st.table(data)

if page=='Line Chart':
    st.subheader('This is the Line Chart')
    #Line Chart 
    st.line_chart(data)
    # I want to show only one line. 
    st.line_chart(data,y=['A'])
elif page=="Area Chart":
    st.subheader('This is the Area Chart')
    # Area chart 
    st.area_chart(data)
    # I want to show only one line. 
    st.area_chart(data,y=['B'])
elif page=='Bar Chart':
    st.subheader('This is the Bar Chart')
    # Bar chart
    st.bar_chart(data) 
    # I want to show only one line. 
    st.bar_chart(data,y=['C'])
elif page=='Subplots':
    fig,ax=plt.subplots()
    ax.scatter(data['A'],data['B'])
    st.pyplot(fig)
elif page=='Altair Chart':
    chart=alt.Chart(data).mark_circle().encode(x='A',y='B')
    st.altair_chart(chart,use_container_width=True  )
    
elif page=='Graphviz':
    st.graphviz_chart(
        """
        digraph{
            Watch-> Like
            Like-> Share
            Share-> Create
            Create-> Edit
            Edit-> Watch

            }
        """
    )

elif page=="Map":
    st.map() 
elif page=='Map with loc':
    data = pd.DataFrame({
        'lat': [37.7749, 40.7128, 34.0522, 41.8781, 47.6062],
        'lon': [-122.4194, -74.0060, -118.2437, -87.6298, -122.3321]
    })

    st.map(data)