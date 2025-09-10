import streamlit as st
import pandas as pd
import numpy as np
from bokeh.plotting import figure, show, output_file
from bokeh.layouts import column
from bokeh.models import ColumnDataSource, RangeTool, Range1d, LinearAxis, HoverTool
from bokeh.palettes import Category10
from bokeh.io import output_notebook

from bokeh.models import ColumnDataSource, HoverTool
from bokeh.models import NumeralTickFormatter

from bokeh.plotting import figure
from streamlit_bokeh import streamlit_bokeh

st.set_page_config(
    page_title="Dynamic Data Chart",
    page_icon="📊",
    layout="wide"
)


#st.title("📊 DATA Chart")
#st.markdown("This app demonstrates various Bokeh plots integrated with Streamlit")

dg=pd.read_csv("data_m.csv")
peaks=pd.read_csv("peak.csv")
# Initialize session state for the slider value
if 'start' not in st.session_state:
    st.session_state.start = 0  # Default value

if 'range' not in st.session_state:
    st.session_state.range = 5000  # Default value


# Display current value
#st.write(f"Current value: {st.session_state.slider_value}")

# Create columns for the buttons to display them side by side
col1, col2, col3, col4 = st.columns([1, 1,1,1])

with col1:
    # Decrease button
    if st.button("Backward"):
        st.session_state.start -= st.session_state.range/2
        if st.session_state.start < 0:
            st.session_state.start = 0
        if st.session_state.start > int(len(dg)):
            st.session_state.start = int(len(dg))

with col2:
    # Increase button
    if st.button("Forward"):
        st.session_state.start += st.session_state.range/2
        if st.session_state.start < 0:
            st.session_state.start = 0
        if st.session_state.start > int(len(dg)):
            st.session_state.start = int(len(dg))


with col3: 
# Slider that reflects the session state value
    start = st.slider(
        "Select a START:",
        min_value=0,
        max_value=int(len(dg)),
        value=int(st.session_state.start),
        step=int(st.session_state.range/2), 
        key="slider_widget"
    )

    # Update session state when slider is moved manually
    if start != st.session_state.start:
        st.session_state.start = start

    # Optional: Add some constraints to prevent going beyond min/max
    if st.session_state.start < 0:
        st.session_state.start = 0
    if st.session_state.start > int(len(dg)):
        st.session_state.start = int(len(dg))

    # Display the updated value
    #st.write(f"Updated value: {st.session_state.slider_value}")

with col4:
    range = st.slider("Select a RANGE", min_value=0, max_value=15000, value=st.session_state.range, step=1000, key="slider_widget2")
    # Update session state when slider is moved manually
    if range != st.session_state.range:
        st.session_state.range = range

    # Optional: Add some constraints to prevent going beyond min/max
    if st.session_state.range < 0:
        st.session_state.range = 0
    if st.session_state.range > 15000:
        st.session_state.range = 15000





end=st.session_state.start+st.session_state.range

if(end>len(dg)):
    end=len(dg)

fi_dg = dg[(dg['index'] > st.session_state.start) & (dg['index'] < end)]
fi_peaks=peaks[(peaks["index"]>st.session_state.start) & (peaks["index"]<end)]

#print(fi_peaks)

number_space=len(fi_peaks)

if(number_space>0):
    avg_space=(max(fi_peaks["index"])-min(fi_peaks["index"]))/number_space
    #print(number_space, avg_space)

source = ColumnDataSource(fi_dg)



p1 = figure(
    height=700,
    width=1700,
    tools="xpan,xwheel_zoom,reset,save",
    x_axis_type="auto",
    x_range=(source.data['index'].min(), source.data['index'].max()),
    title="Plot", 

)

p1.line(x='index', y='value', source=source, legend_label="value", line_width=2, color="#3a64d6")
p1.scatter(x='index', y='Top', source=source, legend_label="Bottom",size=6, color="#82c8e5")

#p1.xaxis.axis_label = "ID"
p1.xaxis.formatter = NumeralTickFormatter(format="0,000")

# 4. Define tooltips
tooltips = [
    ("Index", "@index"),
    ("Value", "@value{0.0000}")
    #("Label", "@label"),
    #("Data X", "$x"), # Special field for data x-coordinate
]




hover = HoverTool(
        tooltips=tooltips,
        mode='vline'
    )
p1.add_tools(hover)
    
p1.legend.location = "top_left"
streamlit_bokeh(p1, use_container_width=False)

st.write("Number of Peaks:", number_space)
if(number_space>0):
    st.write("Average Interval of Peaks", round(avg_space))

#def handle_button_click(start):
#    start=start+range/2


#st.button("FORWARD", on_click=handle_button_click(start))


