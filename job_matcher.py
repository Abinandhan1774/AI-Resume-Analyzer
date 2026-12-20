
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILLS = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Machine Learning",
    "Deep Learning",
    "Generative AI",
    "Data Analysis",
    "Communication",
    "Problem Solving",
    "Java",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "AWS",
    "Azure",
    "Git",
    "Streamlit",
    "Pandas"
]


def calculate_match(resume_text, job_description):

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    match_percentage = round(similarity * 100, 2)

    resume_lower = resume_text.lower()
    job_lower = job_description.lower()

    resume_skills = [
        skill for skill in SKILLS
        if skill.lower() in resume_lower
    ]

    job_skills = [
        skill for skill in SKILLS
        if skill.lower() in job_lower
    ]

    matching_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    return {
        "match_percentage": match_percentage,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills
    }
