def extract_skills(text):
    skills_list = [
        "python", "java", "c++", "sql", "machine learning",
        "deep learning", "data analysis", "ai", "nlp",
        "tensorflow", "pandas", "numpy"
    ]

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def missing_skills(resume_skills, jd_skills):
    return list(set(jd_skills) - set(resume_skills))