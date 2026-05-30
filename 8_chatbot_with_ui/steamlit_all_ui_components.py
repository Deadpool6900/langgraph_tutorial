import streamlit as st
import pandas as pd
import numpy as np
from datetime import date, datetime, time
import altair as alt


# ------------------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------------------
st.set_page_config(
    page_title="Streamlit 2026 UI Showcase",
    page_icon="🧩",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ------------------------------------------------------------
# SAMPLE DATA
# ------------------------------------------------------------
np.random.seed(42)

df = pd.DataFrame(
    {
        "x": np.arange(1, 101),
        "y": np.random.randn(100).cumsum(),
        "category": np.random.choice(["A", "B", "C"], size=100),
        "value": np.random.randint(1, 500, size=100),
    }
)

chart_data = pd.DataFrame(
    np.random.randn(20, 3), columns=["Series A", "Series B", "Series C"]
)


# ------------------------------------------------------------
# HELPERS
# ------------------------------------------------------------
def section(title: str):
    st.divider()
    st.header(title)


# ------------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------------
st.sidebar.title("Navigation")
st.sidebar.caption("Streamlit UI component showcase")

sidebar_select = st.sidebar.selectbox(
    "Select demo mode",
    ["Overview", "Interactive", "Advanced"],
)

sidebar_slider = st.sidebar.slider("Sidebar slider", 0, 100, 25)
sidebar_toggle = st.sidebar.toggle("Enable feature", value=True)
st.sidebar.button("Sidebar button")
st.sidebar.download_button(
    "Download sample CSV",
    data=df.to_csv(index=False),
    file_name="sample.csv",
    mime="text/csv",
)


# ------------------------------------------------------------
# TITLE AREA
# ------------------------------------------------------------
st.title("🧩 Streamlit 2026 Complete UI Showcase")
st.subheader("Comprehensive demonstration of Streamlit UI primitives and layouts")

st.write(
    "This application demonstrates the majority of modern Streamlit UI components, "
    "interaction patterns, layout primitives, media renderers, status elements, "
    "data editors, forms, charts, and stateful widgets available in current Streamlit releases."
)

st.badge("Streamlit")
st.caption("Generated showcase application")


# ------------------------------------------------------------
# METRICS
# ------------------------------------------------------------
section("Metrics and Status")

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("Revenue", "$125K", "+12%")

with m2:
    st.metric("Users", "8,492", "+240")

with m3:
    st.metric("Conversion", "5.4%", "-0.4%")

with m4:
    st.metric("Latency", "182ms", "-14ms")

st.success("Success message")
st.info("Info message")
st.warning("Warning message")
st.error("Error message")
st.exception(ValueError("Example exception renderer"))


# ------------------------------------------------------------
# TEXT ELEMENTS
# ------------------------------------------------------------
section("Text Elements")

st.markdown("### Markdown Support")
st.markdown(
    """
- Bullet lists
- **Bold text**
- *Italic text*
- `Inline code`
- [Links](https://streamlit.io)
"""
)

st.code(
    """
def hello():
    print('Hello Streamlit')
""",
    language="python",
)

st.latex(r"E = mc^2")

st.text("Plain text renderer")

st.json(
    {
        "framework": "streamlit",
        "year": 2026,
        "components": ["widgets", "charts", "layouts"],
    }
)


# ------------------------------------------------------------
# BUTTONS & INPUTS
# ------------------------------------------------------------
section("Input Widgets")

c1, c2 = st.columns(2)

with c1:
    st.button("Standard button")
    st.link_button("Open Streamlit", "https://streamlit.io")
    st.checkbox("Checkbox")
    st.toggle("Toggle switch")

    radio_choice = st.radio(
        "Radio selection",
        ["Option A", "Option B", "Option C"],
        horizontal=True,
    )

    select_choice = st.selectbox(
        "Selectbox",
        ["Apple", "Banana", "Orange"],
    )

    multi_choice = st.multiselect(
        "Multiselect",
        ["Python", "Rust", "Go", "TypeScript"],
        default=["Python", "TypeScript"],
    )

with c2:
    st.text_input("Text input", placeholder="Enter text")
    st.text_area("Text area", height=120)
    st.number_input("Number input", min_value=0, max_value=100, value=10)
    st.slider("Slider", 0, 100, 50)
    st.select_slider("Select slider", options=["Low", "Medium", "High"])

    st.segmented_control(
        "Segmented control",
        ["Daily", "Weekly", "Monthly"],
        selection_mode="single",
    )

    st.pills(
        "Pills selector",
        ["Tag A", "Tag B", "Tag C"],
        selection_mode="multi",
    )

st.write("Radio selected:", radio_choice)
st.write("Selectbox selected:", select_choice)
st.write("Multiselect values:", multi_choice)


# ------------------------------------------------------------
# DATE & TIME INPUTS
# ------------------------------------------------------------
section("Date and Time Widgets")

c1, c2, c3 = st.columns(3)

with c1:
    st.date_input("Date input", value=date.today())

with c2:
    st.time_input("Time input", value=time(12, 30))

with c3:
    st.write("Current datetime")
    st.write(datetime.now())


# ------------------------------------------------------------
# FILES & MEDIA
# ------------------------------------------------------------
section("Files and Media")

uploaded = st.file_uploader(
    "Upload a file",
    type=["csv", "txt", "png", "jpg", "jpeg"],
)

if uploaded:
    st.success(f"Uploaded: {uploaded.name}")

st.audio(
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3"
)

st.video(
    "https://www.w3schools.com/html/mov_bbb.mp4"
)

st.image(
    "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5",
    caption="Image component",
    use_container_width=True,
)


# ------------------------------------------------------------
# TABLES & DATA
# ------------------------------------------------------------
section("Tables and Dataframes")

st.dataframe(df, use_container_width=True)

st.table(df.head(10))

edited_df = st.data_editor(
    df.head(20),
    num_rows="dynamic",
    use_container_width=True,
)

st.write("Edited rows preview")
st.write(edited_df.head())


# ------------------------------------------------------------
# CHARTS
# ------------------------------------------------------------
section("Charts")

st.line_chart(chart_data)
st.bar_chart(chart_data)
st.area_chart(chart_data)

alt_chart = (
    alt.Chart(df)
    .mark_circle(size=80)
    .encode(
        x="x",
        y="y",
        color="category",
        tooltip=["x", "y", "category", "value"],
    )
    .interactive()
)

st.altair_chart(alt_chart, use_container_width=True)


# ------------------------------------------------------------
# LAYOUTS
# ------------------------------------------------------------
section("Layout Components")

st.write("Columns")
col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.info("Column 1")

with col2:
    st.success("Column 2")

with col3:
    st.warning("Column 3")

st.write("Tabs")

tab1, tab2, tab3 = st.tabs(["Overview", "Analytics", "Settings"])

with tab1:
    st.write("Overview content")

with tab2:
    st.line_chart(chart_data)

with tab3:
    st.toggle("Enable notifications")

with st.expander("Expandable section"):
    st.write("Hidden content inside expander")
    st.dataframe(df.head())

container = st.container(border=True)
with container:
    st.write("Container with border")
    st.progress(75)

placeholder = st.empty()
placeholder.info("This content is inside st.empty()")


# ------------------------------------------------------------
# FORMS
# ------------------------------------------------------------
section("Forms")

with st.form("example_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    age = st.slider("Age", 0, 100, 30)

    submitted = st.form_submit_button("Submit form")

    if submitted:
        st.success(f"Submitted for {name} ({email}) age {age}")


# ------------------------------------------------------------
# STATUS ELEMENTS
# ------------------------------------------------------------
section("Status Components")

st.progress(45)

with st.spinner("Loading simulation..."):
    pass

status = st.status("Processing pipeline", expanded=True)
status.write("Loading dataset")
status.write("Validating schema")
status.write("Rendering outputs")
status.update(label="Pipeline complete", state="complete")


# ------------------------------------------------------------
# CHAT ELEMENTS
# ------------------------------------------------------------
section("Chat Components")

with st.chat_message("user"):
    st.write("How do I build Streamlit apps?")

with st.chat_message("assistant"):
    st.write("Use widgets, layouts, and reactive state handling.")

chat_prompt = st.chat_input("Type a message")

if chat_prompt:
    st.toast(f"Received chat input: {chat_prompt}")


# ------------------------------------------------------------
# STATE MANAGEMENT
# ------------------------------------------------------------
section("Session State")

if "counter" not in st.session_state:
    st.session_state.counter = 0

c1, c2 = st.columns(2)

with c1:
    if st.button("Increment counter"):
        st.session_state.counter += 1

with c2:
    if st.button("Reset counter"):
        st.session_state.counter = 0

st.write("Counter value:", st.session_state.counter)


# ------------------------------------------------------------
# FEEDBACK / TOASTS
# ------------------------------------------------------------
section("Feedback Components")

if st.button("Show toast notification"):
    st.toast("This is a toast notification")

feedback = st.feedback("thumbs")

st.write("Feedback value:", feedback)


# ------------------------------------------------------------
# MAPS
# ------------------------------------------------------------
section("Maps")

map_df = pd.DataFrame(
    {
        "lat": np.random.uniform(19.0, 19.2, 100),
        "lon": np.random.uniform(72.8, 73.1, 100),
    }
)

st.map(map_df)


# ------------------------------------------------------------
# ADVANCED / EXPERIMENTAL STYLE AREA
# ------------------------------------------------------------
section("Advanced Patterns")

with st.popover("Open popover"):
    st.write("Popover content")
    st.button("Action inside popover")

st.balloons()

with st.echo():
    sample = [1, 2, 3]
    squared = [x**2 for x in sample]
    print(squared)


# ------------------------------------------------------------
# FOOTER
# ------------------------------------------------------------
st.divider()
st.caption(
    "Streamlit UI showcase completed. Run using: streamlit run app.py"
)
