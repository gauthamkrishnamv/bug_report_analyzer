import os
import sys

# Add src directory to Python path
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from dotenv import load_dotenv
import streamlit as st

from bug_report_analyzer.crew import BugReportAnalyzerCrew

load_dotenv()

# Create folders
os.makedirs("uploaded_logs", exist_ok=True)
os.makedirs("analysis_report", exist_ok=True)

st.set_page_config(
    page_title="AI Bug Report Analyzer",
    layout="wide"
)

st.title("🐞 AI Bug Report Analyzer")
st.markdown(
    "Upload a log file or stack trace for AI-powered debugging analysis."
)

uploaded_file = st.file_uploader(
    "Upload log / stack trace file",
    type=["txt", "log", "md"]
)

if uploaded_file is not None:

    # Save uploaded log
    uploaded_path = os.path.join(
        "uploaded_logs",
        uploaded_file.name
    )

    with open(uploaded_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(f"Uploaded: {uploaded_file.name}")

    # Read content
    with open(uploaded_path, "r", encoding="utf-8") as f:
        bug_report = f.read()

    st.subheader("📄 Uploaded Log Preview")

    st.text_area(
        "Log Content",
        bug_report,
        height=250
    )

    if st.button("Analyze Bug"):

        with st.spinner("Running AI bug analysis..."):

            inputs = {
                "bug_report": bug_report,
                "parsed_trace": bug_report
            }

            result = (
                BugReportAnalyzerCrew()
                .crew()
                .kickoff(inputs=inputs)
            )

            result_text = str(result)

            # Save markdown report
            report_path = (
                "analysis_report/bug_analysis.md"
            )

            with open(report_path, "w") as f:
                f.write(result_text)

        st.success("Analysis Complete")

        st.subheader("🧠 Analysis Report")

        st.markdown(result_text)

        st.download_button(
            label="Download Report",
            data=result_text,
            file_name="bug_analysis.md",
            mime="text/markdown"
        )

        st.info(
            f"Report saved to: {report_path}"
        )