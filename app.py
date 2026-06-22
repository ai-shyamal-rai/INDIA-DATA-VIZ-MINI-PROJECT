import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide") # to make map take wide space

# DATASET - DATA ANALYSIS USING KAGGLE
df = pd.read_csv('india.csv')

# 1.SELECT A STATE DROPDOWN
list_of_states = list(df['State'].unique())
list_of_states.insert(0,"Overall India")




# Creating sidebar
st.sidebar.title('India Ka Data Viz')

# 1.Creating Select a state Dropdown in sidebar
selected_state = st.sidebar.selectbox('Select a State',list_of_states )

# 2.Creating Select Primary Parameter Dropdown in sidebar
primary = st.sidebar.selectbox('Select Primary Parameter',sorted(df.columns))

# 3.Creating Select Secondary Parameter Dropdown in sidebar
secondary = st.sidebar.selectbox('Select Secondary Parameter',sorted(df.columns))

# Button

plot = st.sidebar.button('Plot Graph')

if plot:
    st.text('Size represents primary parameter')
    st.text('Size represents secondary parameter')
    
    # Getting the map for overall india
    if selected_state == "Overall India":
        # plot for india
        fig = px.scatter_mapbox(df, lat='Latitude', lon='Longitude', size=primary,color=secondary,
                                color_continuous_scale=px.colors.sequential.Plasma,  # using these two lines for different colors of secondary column
                                range_color=[df[secondary].quantile(0.05), df[secondary].quantile(0.95)],
                                zoom=4,size_max=35,
                                mapbox_style='carto-positron',width=1200,
                                height=700,hover_name='District')
                                                               # using size parameter to show primary parameter as size
                                                               # using color parameter to show secondary parameter as color
                                                               # using size_max parameter to increase the size of map
                                                               # using width and height parameters to adjust the map
                                                               # using hover_name parameter we get the districts name and we can over it.

        st.plotly_chart(fig,use_container_width=True) # using plotly_chart() function to plot graphs in streamlit
                                                      # using use_container_width=True to adjust map properly in center

    else:
        # plot for state
        state_df = df[df['State'] == selected_state]

        fig = px.scatter_mapbox(state_df, lat='Latitude', lon='Longitude', size=primary, color=secondary,
                                color_continuous_scale=px.colors.sequential.Plasma, # using these two lines for different colors of secondary column
                                range_color=[df[secondary].quantile(0.05), df[secondary].quantile(0.95)],
                                zoom=6, size_max=35,
                                mapbox_style='carto-positron', width=1200,
                                height=700,hover_name='District')
                                             # using size parameter to show primary parameter as size
                                             # using color parameter to show secondary parameter as color
                                             # using size_max parameter to increase the size of map
                                             # using width and height parameters to adjust the map
                                             # using hover_name parameter we get the districts name and we can over it.

        st.plotly_chart(fig, use_container_width=True)  # using plotly_chart() function to plot graphs in streamlit
                                                        # using use_container_width=True to adjust map properly in center


