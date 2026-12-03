import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Graduate Admissions Explorer", page_icon="🎓")


@st.cache_data
def load_data():
    df = pd.read_csv("Admission_Predict_Ver1.1.csv")
    df.columns = df.columns.str.strip()
    return df


df = load_data()

st.title("🎓 Graduate Admissions Explorer")
st.write("Explore how test scores and CGPA relate to the chance of admission.")

# ---- Sidebar filters ----
st.sidebar.header("Filters")
min_cgpa = st.sidebar.slider("Minimum CGPA", 6.5, 10.0, 8.0, 0.1)
research = st.sidebar.selectbox("Research experience", ["All", "Yes", "No"])

view = df[df["CGPA"] >= min_cgpa]
if research == "Yes":
    view = view[view["Research"] == 1]
elif research == "No":
    view = view[view["Research"] == 0]

c1, c2, c3 = st.columns(3)
c1.metric("Students", len(view))
if len(view) > 0:
    c2.metric("Average CGPA", f"{view['CGPA'].mean():.2f}")
    c3.metric("Average chance", f"{view['Chance of Admit'].mean():.0%}")

# ---- Scatter chart ----
if len(view) > 0:
    fig, ax = plt.subplots()
    ax.scatter(view["GRE Score"], view["Chance of Admit"], alpha=0.6)
    ax.set_title("GRE Score vs Chance of Admit")
    ax.set_xlabel("GRE Score")
    ax.set_ylabel("Chance of Admit")
    st.pyplot(fig)
else:
    st.warning("No students match the current filters.")
