
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from backend import get_employee_records, get_salary_statistics, get_sql_insights

# Page configuration
st.set_page_config(
    page_title="Employee Salary Analysis",
    page_icon="📊",
    layout="wide"
)

sns.set_theme(style="whitegrid")

# Dashboard title
st.title("📊 Employee Salary Analysis Dashboard")
st.write("HR Analytics | Salary Insights | Employee Performance")

# Load employee data
records = get_employee_records()
df = pd.DataFrame(records)

# Sidebar filters
st.sidebar.title("Dashboard Filters")

departments = ["All"] + sorted(df["Department"].dropna().unique().tolist())
selected_department = st.sidebar.selectbox(
    "Select Department", departments
)

job_roles = ["All"] + sorted(df["JobRole"].dropna().unique().tolist())
selected_role = st.sidebar.selectbox(
    "Select Job Role", job_roles
)

# Apply filters
filtered_df = df.copy()

if selected_department != "All":
    filtered_df = filtered_df[
        filtered_df["Department"] == selected_department
    ]

if selected_role != "All":
    filtered_df = filtered_df[
        filtered_df["JobRole"] == selected_role
    ]

# Dashboard overview
st.header("Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Employees", len(filtered_df))

col2.metric(
    "Average Salary",
    f"{filtered_df['MonthlyIncome'].mean():,.0f}"
)

col3.metric(
    "Highest Salary",
    f"{filtered_df['MonthlyIncome'].max():,.0f}"
)

col4.metric(
    "Lowest Salary",
    f"{filtered_df['MonthlyIncome'].min():,.0f}"
)

st.divider()

# 1. Department Salary Chart
st.subheader("1. Department-wise Average Salary")

department_data = filtered_df.groupby(
    "Department"
)["MonthlyIncome"].mean()

fig, ax = plt.subplots(figsize=(9, 4))
department_data.plot(kind="bar", ax=ax)
ax.set_ylabel("Average Salary")
ax.set_xlabel("Department")
plt.xticks(rotation=0)
st.pyplot(fig)
plt.close(fig)

# 2. Experience vs Salary
st.subheader("2. Experience vs Average Salary")

experience_data = filtered_df.groupby(
    "TotalWorkingYears"
)["MonthlyIncome"].mean()

fig, ax = plt.subplots(figsize=(9, 4))
experience_data.plot(kind="line", marker="o", ax=ax)
ax.set_xlabel("Total Working Years")
ax.set_ylabel("Average Salary")
st.pyplot(fig)
plt.close(fig)

# 3. Job Role Salary
st.subheader("3. Job Role-wise Average Salary")

role_data = filtered_df.groupby(
    "JobRole"
)["MonthlyIncome"].mean().sort_values()

fig, ax = plt.subplots(figsize=(10, 5))
role_data.plot(kind="barh", ax=ax)
ax.set_xlabel("Average Salary")
st.pyplot(fig)
plt.close(fig)

# 4. Salary Distribution
st.subheader("4. Salary Distribution")

fig, ax = plt.subplots(figsize=(9, 4))
sns.histplot(
    filtered_df["MonthlyIncome"],
    kde=True,
    ax=ax
)
ax.set_xlabel("Monthly Income")
st.pyplot(fig)
plt.close(fig)

# 5. Job Level Salary
st.subheader("5. Job Level-wise Average Salary")

level_data = filtered_df.groupby(
    "JobLevel"
)["MonthlyIncome"].mean()

fig, ax = plt.subplots(figsize=(9, 4))
level_data.plot(kind="bar", ax=ax)
ax.set_xlabel("Job Level")
ax.set_ylabel("Average Salary")
st.pyplot(fig)
plt.close(fig)

st.divider()

# Employee Table
st.header("Employee Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# SQL Insights
st.header("SQL Insights")

insights = get_sql_insights()

for name, data in insights.items():
    with st.expander(name.replace("_", " ").title()):
        st.dataframe(
            pd.DataFrame(data),
            use_container_width=True
        )

st.success("Employee Salary Dashboard Loaded Successfully!")
