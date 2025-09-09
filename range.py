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
#print(len(dg))

#print(peaks)

# Initialize the counter in session state if it doesn't exist
if 'start' not in st.session_state:
    st.session_state.start = 0



col1, col2 = st.columns(2)

with col1:
    start = st.slider("Select a start", min_value=0, max_value=(len(dg)),value=0, step=1000 )


with col2:
    range = st.slider("Select a range", min_value=0, max_value=15000, value=5000, step=1000)

#current_start=start


    
    


# Display the button and link it to the function




end=start+range

if(end>len(dg)):
    end=len(dg)

fi_dg = dg[(dg['index'] > start) & (dg['index'] < end)]
fi_peaks=peaks[(peaks["index"]>start) & (peaks["index"]<end)]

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

p1.xaxis.axis_label = "ID"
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


