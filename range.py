import streamlit as st
import pandas as pd
import numpy as np
# from bokeh.plotting import figure, show, output_file
#from bokeh.layouts import column
#from bokeh.models import ColumnDataSource, RangeTool, Range1d, LinearAxis, HoverTool
#from bokeh.palettes import Category10
#from bokeh.io import output_notebook

from bokeh.models import ColumnDataSource, HoverTool

from bokeh.plotting import figure
from streamlit_bokeh import streamlit_bokeh

st.set_page_config(
    page_title="Dynamic Data Chart",
    page_icon="📊",
    layout="wide"
)

# Title
#st.title("📊 DATA Chart")
#st.markdown("This app demonstrates various Bokeh plots integrated with Streamlit")

dg=pd.read_csv("valid_result.csv")

#print(dg)

col1, col2 = st.columns(2)

with col1:
    start = st.slider("Select a start", 0, 50000)


with col2:
    range = st.slider("Select a range", 0, 50000, 5000)



end=start+range

if(end>50000):
    end=50000

fi_dg = dg[(dg['index'] > start) & (dg['index'] < end)]

#print(fi_dg)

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

p1.xaxis.axis_label = "ID"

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


