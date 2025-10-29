import streamlit as st
from datetime import datetime
import requests
import pandas as pd


API_URL = "http://localhost:8000"


def analytics_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))

    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        try:
            response = requests.post(f"{API_URL}/analytics/", json=payload)
            response.raise_for_status()
            response_data = response.json()
            
            if not response_data:
                st.warning("No data found for the selected date range")
                return
                
            # Print response for debugging
            st.write("API Response:", response_data)
            
            data = {
                "Category": [],
                "Total": [],
                "Percentage": []
            }
            
            # Process each category in the response
            for category, details in response_data.items():
                data["Category"].append(category)
                data["Total"].append(float(details.get("total", 0)))
                data["Percentage"].append(float(details.get("percentage", 0)))
                
            if not data["Category"]:
                st.warning("No expense data available for the selected period")
                return

        except requests.RequestException as e:
            st.error(f"Failed to fetch data: {str(e)}")
            return
        except (KeyError, ValueError, TypeError) as e:
            st.error(f"Error processing data: {str(e)}")
            return

        df = pd.DataFrame(data)
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        st.title("Expense Breakdown By Category")

        st.bar_chart(data=df_sorted.set_index("Category")['Percentage'], width=0, height=0, use_container_width=True)

        df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
        df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)

        st.table(df_sorted)

