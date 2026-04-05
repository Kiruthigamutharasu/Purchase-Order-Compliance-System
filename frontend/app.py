import os
import streamlit as st
import requests
import json
from dotenv import load_dotenv

load_dotenv()

FASTAPI_URL = os.getenv("FASTAPI_URL", "http://127.0.0.1:8000")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "keerthikiruthiga2002@gmail.com") # Can be changed to user's specified admin

st.set_page_config(page_title="PO Validator", layout="wide")

# Navigation & Auth State
st.sidebar.title("PO Validation System")

# Extract email from URL query param if present
query_params = st.query_params
if "email" in query_params:
    st.session_state["user_email"] = query_params["email"]
    # We can clear the query param after consuming it to clean up the URL visually 
    # but Streamlit's new st.query_params behavior makes it slightly tricky, so we just let it be.

user_email = st.session_state.get("user_email")

if not user_email:
    st.sidebar.markdown("### 🔐 Authentication")
    st.sidebar.write("Please log in to validate purchase orders.")
    st.sidebar.markdown(f'<a href="{FASTAPI_URL}/login" target="_self"><button style="background-color:#4CAF50;color:white;padding:10px;border:none;border-radius:5px;cursor:pointer;width:100%;">Login with Google</button></a>', unsafe_allow_html=True)
    st.info("Log in using the Sidebar to access the system.")
else:
    st.sidebar.markdown(f"**Logged in as:** `{user_email}`")
    st.sidebar.markdown(f'<a href="{FASTAPI_URL}/logout" target="_self"><button style="background-color:#f44336;color:white;padding:8px;border:none;border-radius:4px;cursor:pointer;">Logout</button></a>', unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    
    # Dashboard Selection
    dashboard = "User Dashboard"
    if user_email == ADMIN_EMAIL:
        dashboard = st.sidebar.radio("Navigate", ["User Dashboard", "Admin Dashboard"])
        
    if dashboard == "User Dashboard":
        st.title("👤 User Dashboard - Upload PO")
        
        uploaded_file = st.file_uploader("Upload Purchase Order PDF", type=["pdf"])
        
        if uploaded_file:
            if st.button("Validate Document"):
                with st.spinner("Validating Document..."):
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                    data = {"email": user_email}
                    
                    try:
                        response = requests.post(f"{FASTAPI_URL}/upload", files=files, data=data)
                        if response.status_code == 200:
                            res_json = response.json()
                            if "error" in res_json:
                                st.error(res_json["error"])
                            else:
                                if res_json["status"] == "Approved":
                                    st.success("✅ Status: Approved! The PO meets all compliance rules.")
                                    st.write("An email notification has been sent.")
                                else:
                                    st.error("❌ Status: Rejected. Issues found:")
                                    for issue in res_json["issues"]:
                                        st.warning(f"- {issue}")
                                    st.info("An email notification with these issues has been sent to you.")
                        else:
                            st.error(f"Server error: {response.text}")
                    except Exception as e:
                        st.error(f"Failed to connect to API: {e}")

    elif dashboard == "Admin Dashboard":
        st.title("🧑‍💼 Admin Dashboard")
        st.write("View all validated Purchase Orders across the system.")
        
        if st.button("Refresh Data"):
            pass
            
        try:
            response = requests.get(f"{FASTAPI_URL}/documents")
            if response.status_code == 200:
                docs = response.json()
                if not docs:
                    st.info("No records found in database.")
                else:
                    # Clean up the issues JSON string to be readable in DataFrame
                    display_docs = []
                    for d in docs:
                        d_copy = d.copy()
                        if d_copy["issues"]:
                            try:
                                issues_list = json.loads(d_copy["issues"])
                                d_copy["issues"] = ", ".join(issues_list)
                            except:
                                pass
                        display_docs.append(d_copy)
                        
                    st.dataframe(display_docs, use_container_width=True)
            else:
                st.error("Failed to fetch documents from server.")
        except Exception as e:
            st.error(f"Failed to connect to API: {e}")