import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Retail Sales & Revenue Analytics", page_icon="📊", layout="wide")

st.title("📊 Retail Sales & Revenue Analytics Dashboard")
st.caption("Explore sales performance, revenue trends, products and regions.")

@st.cache_data
def load_sample():
    return pd.read_csv("data/sample_sales_data.csv", parse_dates=["Order_Date"])

uploaded = st.sidebar.file_uploader("Upload your sales CSV", type=["csv"])
try:
    data = pd.read_csv(uploaded, parse_dates=["Order_Date"]) if uploaded else load_sample()
except Exception as e:
    st.error(f"Could not read the uploaded file: {e}")
    st.stop()

required = {"Order_ID","Order_Date","Product","Category","Quantity","Unit_Price","Discount","Region","City","Revenue"}
missing = required - set(data.columns)
if missing:
    st.error("Your CSV is missing these required columns: " + ", ".join(sorted(missing)))
    st.stop()

data["Order_Date"] = pd.to_datetime(data["Order_Date"], errors="coerce")
data["Revenue"] = pd.to_numeric(data["Revenue"], errors="coerce").fillna(0)
data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce").fillna(0)
data = data.dropna(subset=["Order_Date"])

st.sidebar.header("Filters")
min_date, max_date = data["Order_Date"].min().date(), data["Order_Date"].max().date()
date_range = st.sidebar.date_input("Order date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)
if isinstance(date_range, tuple) and len(date_range) == 2:
    data = data[(data["Order_Date"].dt.date >= date_range[0]) &
                (data["Order_Date"].dt.date <= date_range[1])]
categories = sorted(data["Category"].dropna().unique())
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)
regions = sorted(data["Region"].dropna().unique())
selected_regions = st.sidebar.multiselect("Region", regions, default=regions)
data = data[data["Category"].isin(selected_categories) & data["Region"].isin(selected_regions)]

if data.empty:
    st.warning("No records match the selected filters. Change the filters to see results.")
    st.stop()

total_revenue = data["Revenue"].sum()
total_orders = data["Order_ID"].nunique()
total_units = data["Quantity"].sum()
avg_order = total_revenue / total_orders if total_orders else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
c2.metric("Total Orders", f"{total_orders:,}")
c3.metric("Units Sold", f"{total_units:,.0f}")
c4.metric("Average Order Value", f"₹{avg_order:,.0f}")

st.divider()
left,right = st.columns(2)
monthly = data.set_index("Order_Date").resample("MS")["Revenue"].sum().reset_index()
with left:
    st.subheader("Monthly Revenue Trend")
    fig = px.line(monthly, x="Order_Date", y="Revenue", markers=True,
                  labels={"Order_Date":"Month","Revenue":"Revenue (₹)"})
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Revenue by Category")
    cat = data.groupby("Category", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False)
    fig = px.pie(cat, names="Category", values="Revenue", hole=0.45)
    st.plotly_chart(fig, use_container_width=True)

left,right = st.columns(2)
with left:
    st.subheader("Top 10 Products by Revenue")
    top = data.groupby("Product", as_index=False)["Revenue"].sum().nlargest(10,"Revenue")
    fig = px.bar(top.sort_values("Revenue"), x="Revenue", y="Product", orientation="h",
                 labels={"Revenue":"Revenue (₹)"})
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Revenue by Region")
    reg = data.groupby("Region", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False)
    fig = px.bar(reg, x="Region", y="Revenue", color="Region", labels={"Revenue":"Revenue (₹)"})
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Sales Data")
st.dataframe(data.sort_values("Order_Date", ascending=False), use_container_width=True, hide_index=True)
st.download_button("Download filtered data as CSV", data.to_csv(index=False).encode("utf-8"),
                   file_name="filtered_sales_data.csv", mime="text/csv")

st.subheader("Business Insights")
best_product = data.groupby("Product")["Revenue"].sum().idxmax()
best_category = data.groupby("Category")["Revenue"].sum().idxmax()
best_region = data.groupby("Region")["Revenue"].sum().idxmax()
st.markdown(
    f"- **Top product:** {best_product}\n"
    f"- **Top category:** {best_category}\n"
    f"- **Leading region:** {best_region}\n"
    f"- **Average order value:** ₹{avg_order:,.2f}"
)
st.caption("Sample data is synthetic and intended for learning/demo purposes. Replace it with authorized real data before business use.")
