import streamlit as st
import pandas as pd
import plotly.express as px
def show_dashboard():


    # Load Dataset

    @st.cache_data
    def load_data():
        return pd.read_excel(
            "Telco_customer_churn.xlsx/Telco_customer_churn.xlsx"
        )

    df = load_data()

    # Custom Design

    st.markdown("""
    <style>
    .main {
        background-color: #f5f7fb;
    }
    h1 {
        color: #17365d;
        font-weight: bold;
    }
    h2, h3 {
        color: #23476b;
    }
    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 10px;
        border: 1px solid #dce3ed;
    }
    [data-testid="stMetricValue"] {
        color: #1769aa;
    }
    .block-container {
        padding-top: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

    # Dashboard Heading

    st.title("Customer Churn Analytics")
    st.write("Telecom Customer Insights and Analysis")

    st.divider()

    # Sidebar Filters

    st.sidebar.header("Dashboard Filters")

    contract_list = ["All"] + sorted(
        df["Contract"].dropna().unique().tolist()
    )

    selected_contract = st.sidebar.selectbox(
        "Select Contract",
        contract_list
    )

    churn_list = ["All"] + sorted(
        df["Churn Label"].dropna().unique().tolist()
    )

    selected_churn = st.sidebar.selectbox(
        "Select Churn Status",
        churn_list
    )

    # Apply Filters

    filtered_df = df.copy()

    if selected_contract != "All":
        filtered_df = filtered_df[
            filtered_df["Contract"] == selected_contract
        ]

    if selected_churn != "All":
        filtered_df = filtered_df[
            filtered_df["Churn Label"] == selected_churn
        ]

    # KPI Cards

    total = len(filtered_df)

    churned = int(filtered_df["Churn Value"].sum())

    retained = total - churned

    rate = (churned / total * 100) if total > 0 else 0

    st.subheader("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Customers", f"{total:,}")
    col2.metric("Churned Customers", f"{churned:,}")
    col3.metric("Retained Customers", f"{retained:,}")
    col4.metric("Churn Rate", f"{rate:.2f}%")

    st.divider()

    # First Row Charts

    st.subheader("Customer Churn Analysis")

    col1, col2 = st.columns(2)

    with col1:
        churn_count = filtered_df["Churn Label"].value_counts().reset_index()
        churn_count.columns = ["Status", "Customers"]

        fig1 = px.pie(
            churn_count,
            names="Status",
            values="Customers",
            hole=0.5,
            title="Churn Distribution",
            color_discrete_sequence=["#2878B5", "#F4A261"]
        )

        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        contract_data = (
            filtered_df.groupby("Contract")["Churn Value"]
            .mean()
            .reset_index()
        )

        contract_data["Churn Value"] *= 100

        fig2 = px.bar(
            contract_data,
            x="Contract",
            y="Churn Value",
            title="Churn Rate by Contract",
            labels={"Churn Value": "Churn Rate (%)"},
            color="Contract",
            color_discrete_sequence=["#2878B5", "#49A078", "#F4A261"]
        )

        st.plotly_chart(fig2, use_container_width=True)

    # Second Row Charts

    col3, col4 = st.columns(2)

    with col3:
        fig3 = px.histogram(
            filtered_df,
            x="Monthly Charges",
            color="Churn Label",
            title="Monthly Charges Distribution",
            barmode="overlay",
            opacity=0.7,
            color_discrete_sequence=["#2878B5", "#F4A261"]
        )

        st.plotly_chart(fig3, use_container_width=True)

    with col4:
        fig4 = px.histogram(
            filtered_df,
            x="Tenure Months",
            color="Churn Label",
            title="Customer Tenure Analysis",
            color_discrete_sequence=["#2878B5", "#F4A261"]
        )

        st.plotly_chart(fig4, use_container_width=True)

    # Internet Service Analysis

    st.subheader("Internet Service Analysis")

    internet_data = (
        filtered_df.groupby("Internet Service")["Churn Value"]
        .mean()
        .reset_index()
    )

    internet_data["Churn Value"] *= 100

    fig5 = px.bar(
        internet_data,
        x="Internet Service",
        y="Churn Value",
        title="Churn Rate by Internet Service",
        color="Internet Service",
        labels={"Churn Value": "Churn Rate (%)"}
    )

    st.plotly_chart(fig5, use_container_width=True)
    st.divider()

    st.subheader("Customer Data")

    st.dataframe(
    filtered_df,
    use_container_width=True
    )
    # Footer

    st.divider()

    st.caption(
        "Customer Churn Analytics Dashboard | "
        "Data Source: Telco Customer Churn Dataset"
    )
    st.divider()
   # Customer Information Input Form

    st.markdown("---")
    st.subheader("Customer Information")
    st.write("Enter customer details below.")

    with st.form("customer_information_form"):

        col1, col2 = st.columns(2)

        with col1:
            gender = st.selectbox(
                "Gender",
                ["Male", "Female"]
            )

            tenure = st.number_input(
                "Tenure (Months)",
                min_value=0,
                max_value=100,
                value=12
            )

            contract = st.selectbox(
                "Contract",
                ["Month-to-month", "One year", "Two year"]
            )

        with col2:
            monthly_charges = st.number_input(
                "Monthly Charges",
                min_value=0.0,
                value=70.0
            )

            internet_service = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"]
            )

            payment_method = st.selectbox(
                "Payment Method",
                ["Electronic check", "Mailed check",
                 "Bank transfer", "Credit card"]
            )

        submit = st.form_submit_button(
            "Submit Customer Information"
        )

    if submit:

        st.success("Customer Information Submitted Successfully!")

        customer_info = {
            "Gender": gender,
            "Tenure": tenure,
            "Contract": contract,
            "Monthly Charges": monthly_charges,
            "Internet Service": internet_service,
            "Payment Method": payment_method
        }

        st.subheader("Customer Details")
        st.dataframe(
            pd.DataFrame([customer_info]),
            use_container_width=True
        )