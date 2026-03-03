import streamlit as st
import pandas as pd
from parser_engine import get_text_from_any
from utils import extract_emails, clean_text
from mail_engine import batch_send_emails
import io

def app():
    st.set_page_config(page_title="Resume Emailer", page_icon="📧", layout="wide")
    st.title("Resume Emailer 📧")
    st.markdown("""
        **Welcome to the Automated Resume Emailer Application.** 
        1. **Upload** resumes (PDF, DOCX, TXT).
        2. **Extract** emails addresses automatically.
        3. **Send** personalized emails in batch.
    """)

    # --- Sidebar for SMTP Configuration ---
    st.sidebar.header("SMTP Configuration")
    smtp_server = st.sidebar.text_input("SMTP Server", value="smtp.gmail.com")
    smtp_port = st.sidebar.number_input("SMTP Port", value=587)
    sender_email = st.sidebar.text_input("Sender Email", placeholder="your_email@gmail.com")
    sender_password = st.sidebar.text_input("Sender Password", type="password", help="Use an App Password for Gmail.")
    
    st.sidebar.markdown("---")
    st.sidebar.info("""
        **Using Gmail?** 
        You MUST use an [App Password](https://myaccount.google.com/apppasswords) if 2FA is enabled.
    """)

    # --- Main Area ---
    st.header("1. Upload Resumes")
    uploaded_files = st.file_uploader("Upload files (PDF, DOCX, TXT)", accept_multiple_files=True, type=["pdf", "docx", "txt"])

    if uploaded_files:
        st.header("2. Extracting Emails")
        data = []
        for file in uploaded_files:
            try:
                text = get_text_from_any(file)
                emails = extract_emails(text)
                filename = file.name
                
                # Combine info
                for email in emails:
                   data.append({"Filename": filename, "Email": email})
            except Exception as e:
                st.error(f"Error processing {file.name}: {e}")

        if data:
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
            
            # --- Email Composition ---
            st.header("3. Compose Email")
            subject = st.text_input("Subject", placeholder="Job Opportunity")
            body_template = st.text_area("Body", placeholder="Hello {email},\n\nWe review your resume and would like to talk...", height=200)
            st.info("Tip: Use `{email}` in the body to personalize the message.")

            # Selection (User can select emails to send to)
            selected_indices = st.multiselect("Select Recipients", df['Email'].unique(), default=df['Email'].unique().tolist())
            
            if st.button("🚀 Send Emails"):
                if not sender_email or not sender_password:
                    st.warning("Please configure your sender email and password.")
                elif not selected_indices:
                    st.warning("Please select at least one recipient.")
                else:
                    with st.spinner("Sending emails..."):
                        results = batch_send_emails(smtp_server, smtp_port, sender_email, sender_password, selected_indices, subject, body_template)
                        
                        # Show results
                        st.header("Results")
                        results_df = pd.DataFrame(results)
                        st.dataframe(results_df, use_container_width=True)
                        
                        success_count = results_df[results_df['status'] == True].shape[0]
                        total_count = results_df.shape[0]
                        
                        st.success(f"Sent {success_count} of {total_count} emails successfully!")
        else:
            st.warning("No email addresses found in the uploaded files.")
    
if __name__ == "__main__":
    app()
