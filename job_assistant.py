def create_job_prompt(job_description, resume, task):

    tasks = {
        "Job Analysis": """
        Analyze the job description.
        Explain required skills, qualifications,
        responsibilities and eligibility.
        """,

        "Resume Matching": """
        Compare the resume with the job description.
        Provide an estimated matching score out of 100,
        matching skills, missing skills and suggestions.
        Do not invent qualifications.
        """,

        "Cover Letter": """
        Write a professional and personalized cover letter.
        Use only the candidate's actual qualifications.
        """,

        "HR Message": """
        Write a short professional LinkedIn message
        to the recruiter for this opportunity.
        """,

        "Interview Preparation": """
        Generate 15 job-specific interview questions
        with clear sample answers.
        Include technical and HR questions.
        """
    }

    return f"""
    You are a professional AI career assistant.

    Job Description:
    {job_description}

    Candidate Resume:
    {resume}

    Task:
    {tasks.get(task, task)}

    Give a clear, structured and practical response.
    """