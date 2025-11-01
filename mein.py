# from enum import unique
#
# import pandas as pd
# import streamlit as st
# import plotly .express as px
#
# st.set_page_config(page_title="Student records Dashboard",layout="wide")
# st.title("Student records Dashboard")
# df=pd.read_csv("student_record.csv")
# st.sidebar.header("Filter data")
# # marks=st.sidebar.multiselect("select marks",df["marks"],unique())
# marks = st.sidebar.multiselect("Select Marks", df["marks"].unique())
#
# Class=st.sidebar.selectbox("select Class:",["first","second","third","fouth","All"])
# filtered_df = df.copy()   # start from full dataframe
#
# if Class:
#     filtered_df = filtered_df[filtered_df["Class"].isin(Class)]

# if marks:
#     filtered_df = filtered_df[filtered_df["marks"].isin(marks)]
#
# st.subheader("top player summary")
# st.dataframe(filtered_df.head(14))
# st.subheader("top student")

import pandas as pd
import streamlit as st
import plotly.express as px


st.set_page_config(page_title="🎓 Student Records Dashboard", layout="wide")


st.title("🎓🎗️Student Records Dashboard")


df = pd.read_csv("student_record.csv")


st.sidebar.header("⚙️ Filter Data")

marks = st.sidebar.multiselect("🏅 Select Marks", sorted(df["marks"].unique()))
Class = st.sidebar.selectbox("🏫 Select Class", ["All"] + sorted(df["Class"].unique()))

filtered_df = df.copy()

if Class != "All":
    filtered_df = filtered_df[filtered_df["Class"] == Class]
if marks:
    filtered_df = filtered_df[filtered_df["marks"].isin(marks)]


st.subheader("📋 Top Player Summary")
st.dataframe(filtered_df.head(14))


st.subheader("🌟 Top Student")

# Optional: Show top scorer (if marks column exists)
# krn hai tu kr loooooo mere jaan
if not filtered_df.empty:
    top_student = filtered_df.loc[filtered_df["marks"].idxmax()]
    st.success(f"🏆 **{top_student['Name']}** scored **{top_student['marks']} marks** in Class **{top_student['Class']}**!")
else:
    st.warning("⚠️ No data available for selected filters.")

st.subheader("🫶sabse acha student hai usk liya🫶")
fig = px.bar(
    filtered_df.sort_values("marks", ascending=False).head(5),
    x="Name",
    y="marks",
    color="Subject",
    title="📊 Top 13 Students by Marks (Subject-wise)"
)

st.plotly_chart(fig,use_container_width=True)
csv = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button("💾 Download Filtered Data", csv, "filtered_students.csv", "text/csv")



























































# from enum import unique
# import pandas as pd
# import streamlit as st
# import plotly.express as px
#
# # ---------------- PAGE CONFIG ----------------
# st.set_page_config(page_title="Student Records Dashboard", layout="wide")
#
# # ---------------- TITLE ----------------
# st.title("🎓 Student Records Dashboard")
#
# # ---------------- LOAD DATA ----------------
# # Make sure student_record.csv file is in same folder as this file
# df = pd.read_csv("student_record.csv")
#
# # ---------------- SIDEBAR FILTERS ----------------
# st.sidebar.header("🔍 Filter Data")
#
# # Unique marks and class values
# marks_unique = df["marks"].unique()
# class_unique = df["Class"].unique().tolist()
# class_unique.append("All")
#
# # Sidebar filters
# selected_marks = st.sidebar.multiselect("Select Marks:", marks_unique)
# selected_class = st.sidebar.selectbox("Select Class:", class_unique)
#
# # ---------------- APPLY FILTERS ----------------
# filtered_df = df.copy()
#
# if selected_marks:
#     filtered_df = filtered_df[filtered_df["marks"].isin(selected_marks)]
#
# if selected_class != "All":
#     filtered_df = filtered_df[filtered_df["Class"] == selected_class]
#
# # ---------------- DASHBOARD METRICS ----------------
# st.subheader("📊 Summary Metrics")
#
# col1, col2, col3 = st.columns(3)
# with col1:
#     st.metric("Total Students", len(filtered_df))
# with col2:
#     st.metric("Average Marks", round(filtered_df["marks"].mean(), 2))
# with col3:
#     st.metric("Highest Marks", filtered_df["marks"].max())
#
# # ---------------- DATA VISUALIZATION ----------------
# st.subheader("📈 Marks Distribution")
#
# fig = px.histogram(
#     filtered_df,
#     x="marks",
#     nbins=10,
#     title="Marks Distribution of Students",
#     color="Class",
#     template="plotly_white"
# )
# st.plotly_chart(fig, use_container_width=True)
#
# # ---------------- SHOW FILTERED DATA ----------------
# st.subheader("🧾 Filtered Student Data")
# st.dataframe(filtered_df, use_container_width=True)
