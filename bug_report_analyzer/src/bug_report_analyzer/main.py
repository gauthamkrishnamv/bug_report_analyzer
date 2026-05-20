import os
from dotenv import load_dotenv
from bug_report_analyzer.crew import BugReportAnalyzerCrew

load_dotenv()

bug_report = """
Application crashes during login.

java.lang.NullPointerException
    at com.example.AuthService.login(AuthService.java:42)
"""


inputs = {
    "bug_report": bug_report,
    "parsed_trace": bug_report
}


result = BugReportAnalyzerCrew().crew().kickoff(inputs=inputs)

print(result)


# Create folder if it doesn't exist
os.makedirs("analysis_report", exist_ok=True)

# Save analysis report
output_path = "analysis_report/bug_analysis.md"

with open(output_path, "w") as f:
    f.write(str(result))

print(f"\nSaved to {output_path}")

print("\nSaved to bug_analysis.md")