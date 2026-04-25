#!/usr/bin/env python
from dotenv import load_dotenv
load_dotenv()
import sys
import warnings

from datetime import datetime

from resume_analyzer.crew import ResumeAnalyzer

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'resume_text': """
            John Doe
            Software Engineer with 5 years of experience.
            Skills: Python, Django, React, PostgreSQL.
            Worked at TechCorp (2019-2024) as Backend Developer.
            Achievements: Reduced API latency by 40%, led team of 5.
        """,
        'job_description': """
            We are hiring a Python Backend Developer.
            Required skills: Python, REST APIs, SQL, Django.
            Nice to have: React, Docker, AWS.
            3+ years of experience required.
        """
    }

    try:
        ResumeAnalyzer().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

if __name__ == "__main__":
    run()

