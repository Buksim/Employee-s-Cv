import streamlit as st

st.title("👔 Job Employees")

st.write("Welcome to the Manager Employee Dashboard")

employees = {
    "Samuel Simeon": {
        "Job": "Software Developer",
        "Experience": "8 Years",
        "Skills": "Python, HTML, CSS, Streamlit",
        "Education": "B.Sc. Computer Science, Computer Analysis and Programming"
    },

    "Sarah Johnson": {
        "Job": "Graphic Designer",
        "Experience": "3 Years",
        "Skills": "Photoshop, Canva",
        "Education": "B.A. Fine Arts"
    },

    "Michael Brown": {
        "Job": "Data Analyst",
        "Experience": "2 Years",
        "Skills": "Python, Excel, SQL",
        "Education": "B.Sc. Statistics"
    },

    "Emily Davis": {
        "Job": "Marketing Officer",
        "Experience": "4 Years",
        "Skills": "Marketing, Communication",
        "Education": "B.Sc. Marketing"
    },

    "Daniel Wilson": {
        "Job": "Accountant",
        "Experience": "3 Years",
        "Skills": "Excel, Accounting",
        "Education": "B.Sc. Accounting"
    }
}

name = st.selectbox(
    "Select an Employee",
    employees.keys()
)

st.header("📄 Employee CV")

st.write("**Name:**", name)
st.write("**Job:**", employees[name]["Job"])
st.write("**Experience:**", employees[name]["Experience"])
st.write("**Skills:**", employees[name]["Skills"])
st.write("**Education:**", employees[name]["Education"])