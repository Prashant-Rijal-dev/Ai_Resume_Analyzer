import streamlit as st
import requests
import pandas as pd

# --- Page Configuration ---
st.set_page_config(
    page_title="Resume Screener",
    page_icon="📄",
    layout="wide"
)

# --- Backend URL ---
BACKEND_URL = "http://127.0.0.1:8000/match-resumes"

# --- UI Elements ---
st.title("📄 PDF Resume Screening Assistant")
st.markdown("Upload a PDF job description and multiple PDF resumes to find the best candidates.")

st.sidebar.header("Instructions")
st.sidebar.info(
    """
    1. **Upload Job Description**: Provide the job description as a PDF file.
    2. **Upload Resumes**: Upload one or more candidate resumes in PDF format.
    3. **Screen Resumes**: Click the 'Screen Resumes' button to start the analysis.
    4. **View Results**: The ranked list of candidates will appear below.
    """
)

# --- File Uploaders ---
st.subheader("Step 1: Upload Your PDF Files")
col1, col2 = st.columns(2)

with col1:
    # UPLOADER 1: JOB DESCRIPTION (NOW ACCEPTS PDF)
    job_description_file = st.file_uploader(
        "**Upload Job Description (PDF)**",
        type=['pdf'],  
        help="Upload the job description in PDF format."
    )

with col2:
    # UPLOADER 2: RESUMES (PDF)
    resume_files = st.file_uploader(
        "**Upload Candidate Resumes (PDF)**",
        type=['pdf'],
        accept_multiple_files=True,
        help="Upload one or more candidate resumes here."
    )

# --- Screening Button and Logic ---
if st.button("✨ Screen Resumes", type="primary", use_container_width=True):
    if job_description_file is None:
        st.error(" Please upload a PDF job description.")
    elif not resume_files:
        st.error(" Please upload at least one PDF resume.")
    else:
        with st.spinner("Analyzing resumes... This might take a moment."):
            try:
                files_to_send = [
                    ('job_description', (job_description_file.name, job_description_file.getvalue(), job_description_file.type))
                ]
                for resume_file in resume_files:
                    files_to_send.append(
                        ('resumes', (resume_file.name, resume_file.getvalue(), resume_file.type))
                    )

                response = requests.post(BACKEND_URL, files=files_to_send)
                response.raise_for_status()

                results_data = response.json()
                
                if results_data and "results" in results_data:
                    st.success("Analysis complete!")
                    st.subheader("Screening Results")
                    
                    results_df = pd.DataFrame(results_data["results"])
                    results_df.rename(columns={'name': 'Resume Filename', 'score': 'Similarity Score (%)'}, inplace=True)
                    
                    st.dataframe(
                        results_df,
                        use_container_width=True,
                        hide_index=True,
                        column_config={
                            "Similarity Score (%)": st.column_config.ProgressColumn(
                                "Similarity Score (%)",
                                format="%.2f%%",
                                min_value=0,
                                max_value=100,
                            ),
                        }
                    )
                else:
                    st.warning("No results were returned from the backend.")

            except requests.exceptions.RequestException as e:
                st.error(f"Failed to connect to the backend. Please ensure it's running. Error: {e}")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")