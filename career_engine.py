SKILLS_DATABASE = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Machine Learning",
    "Deep Learning",
    "Data Analysis",
    "Java",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "Azure",
    "AWS",
    "Cloud",
    "Git",
    "Linux"
]


CAREER_PATHS = {

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Power BI"
    ],

    "Data Scientist": [
        "Python",
        "SQL",
        "Machine Learning",
        "Data Analysis"
    ],

    "Cloud Engineer": [
        "Azure",
        "AWS",
        "Cloud",
        "Linux"
    ],

    "Software Developer": [
        "Java",
        "Python",
        "Git"
    ]
}


def extract_skills(
    resume_text
):

    found_skills = []

    resume_text = resume_text.lower()

    for skill in SKILLS_DATABASE:

        if skill.lower() in resume_text:
            found_skills.append(
                skill
            )

    return found_skills


def recommend_career(
    user_skills
):

    best_career = None

    best_score = -1

    for career, required_skills in CAREER_PATHS.items():

        score = len(
            set(user_skills)
            &
            set(required_skills)
        )

        if score > best_score:

            best_score = score

            best_career = career

    return best_career


def find_skill_gap(
    user_skills,
    career
):

    required_skills = CAREER_PATHS[
        career
    ]

    missing_skills = []

    for skill in required_skills:

        if skill not in user_skills:

            missing_skills.append(
                skill
            )

    return missing_skills