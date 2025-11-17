import streamlit as st
import pandas as pd
import time

# ---- PAGE CONFIG ----
st.set_page_config(
    page_title="My Streamlit App",
    page_icon="🚀",
    layout="wide"
)

# ---- HEADER ----
st.title("🚀 My Upgraded Streamlit App")
st.write("Welcome! This app is now fully upgraded with multiple sections and cool features.")


# ---- SIDEBAR ----
st.sidebar.title("🔧 Navigation")
page = st.sidebar.radio("Go to", ["Home", "User Greeting", "Data Table", "Charts", "About"])

st.sidebar.info("Made with ❤️ using Streamlit")


# ---- PAGE 1: HOME ----
if page == "Home":
    st.header("🏠 Home")
    st.write("This is your home page. Add anything you want here.")
    st.image("https://picsum.photos/800/300", caption="Random cover image")

    with st.expander("ℹ️ App Instructions"):
        st.write("""
        - Use the sidebar to navigate  
        - Enter your name  
        - Explore data visualizations  
        - Enjoy the upgraded UI!
        """)


# ---- PAGE 2: USER GREETING ----
elif page == "User Greeting":
    st.header("👤 User Greeting Section")

    name = st.text_input("Enter your name:")
    if st.button("Say Hello"):
        if name:
            st.success(f"Hello, **{name}**! Welcome to the better version of your Streamlit app 🎉")
        else:
            st.warning("Please enter a name first!")


# ---- PAGE 3: DATA TABLE ----
elif page == "Data Table":
    st.header("📊 Sample Data Table")

    df = pd.DataFrame({
        "Name": ["John", "Sarah", "Mike", "Anna"],
        "Age": [25, 30, 35, 28],
        "City": ["NY", "LA", "Chicago", "Houston"]
    })

    st.dataframe(df)


# ---- PAGE 4: CHARTS ----
elif page == "Charts":
    st.header("📈 Sample Charts")

    chart_data = pd.DataFrame({
        "Numbers": [10, 20, 30, 40, 50],
        "Values": [5, 15, 45, 20, 60]
    })

    st.subheader("Line Chart")
    st.line_chart(chart_data)

    st.subheader("Bar Chart")
    st.bar_chart(chart_data)

    st.subheader("Area Chart")
    st.area_chart(chart_data)


# ---- PAGE 5: ABOUT ----
elif page == "About":
    st.header("ℹ️ About This App")
    st.write("""
    This Streamlit app was automatically generated and enhanced by AI  
    to help you learn and deploy apps faster 🚀  
    """)

    st.markdown("**Made with ❤️ by bestobenAE**")


# ---- FOOTER ----
st.markdown("---")
st.caption("🚀 Streamlit App Powered by Python & Streamlit")
