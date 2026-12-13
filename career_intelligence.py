def create_career_prompt(education, skills, goal, task):

    tasks = {
        "Skill Gap Analysis": """
        Analyze the candidate's current skills.
        Identify missing technical and soft skills.
        Categorize them into high, medium and low priority.
        Suggest free learning resources.
        """,

        "Career Roadmap": """
        Create a personalized career roadmap.
        Include monthly learning targets,
        programming languages, projects,
        certifications and internship preparation.
        Make the roadmap suitable for a beginner.
        """,

        "Job Recommendations": """
        Suggest suitable job roles and internships
        based on the candidate's current skills.
        Explain eligibility and preparation requirements.
        Do not invent live job vacancies.
        """,

        "Project Recommendations": """
        Recommend 10 practical projects.
        Divide them into beginner, intermediate
        and advanced levels.
        Include required skills and technologies.
        """,

        "Certification Recommendations": """
        Recommend relevant free or affordable
        certifications for career development.
        Explain their benefits and priority.
        Do not claim unverified certificates are free.
        """
    }

    return f"""
    You are a professional AI career mentor.

    Education: {education}
    Current Skills: {skills}
    Career Goal: {goal}

    Task:
    {tasks.get(task, task)}

    Provide practical, structured and realistic guidance.
    Do not invent candidate qualifications.
    """