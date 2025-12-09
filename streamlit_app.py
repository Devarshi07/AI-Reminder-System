import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("🔔 AI Reminder System")

# Create Reminder
st.header("Create Reminder")
reminder_text = st.text_area(
    "What do you want to be reminded about?",
    placeholder="e.g., Call Mom tomorrow at 10 AM",
    height=100,
    key="reminder_input"  # Add unique key
)

if st.button("Create Reminder", key="create_btn"):
    if reminder_text:
        try:
            response = requests.post(
                f"{API_URL}/reminders/",
                json={"text": reminder_text}
            )
            
            if response.status_code == 200:
                data = response.json()
                st.success(data["message"])
                
                # Show created reminders
                for r in data["reminders"]:
                    st.info(f"📅 {r['date']} at {r['time']} - {r['description']}")
                
                # Show warnings if any
                if "warnings" in data:
                    for warning in data["warnings"]:
                        st.warning(warning)
                
                
            else:
                st.error("Failed to create reminder")
        
        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to server. Is FastAPI running?")
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a reminder")

# View Reminders
st.header("All Reminders")

if st.button("Refresh", key="refresh_btn"):
    pass  # Button click will auto-refresh the page

try:
    response = requests.get(f"{API_URL}/reminders/")
    
    if response.status_code == 200:
        reminders = response.json()
        
        if reminders:
            for idx, r in enumerate(reminders):
                col1, col2 = st.columns([4, 1])
                
                with col1:
                    st.write(f"📅 **{r['date']}** at **{r['time']}**")
                    st.write(f"📝 {r['description']}")
                
                with col2:
                    # Use unique key for each delete button
                    if st.button("Delete", key=f"del_{r['id']}_{idx}"):
                        try:
                            del_response = requests.delete(f"{API_URL}/reminders/{r['id']}")
                            if del_response.status_code == 200:
                                st.success("Deleted!")
                                st.rerun()  # Only rerun after successful delete
                        except Exception as e:
                            st.error(f"Error: {e}")
                
                st.divider()
        else:
            st.info("No reminders yet")
    else:
        st.error("Failed to fetch reminders")

except requests.exceptions.ConnectionError:
    st.error("Cannot connect to server")
except Exception as e:
    st.error(f"Error: {e}")