
import csv
import random
from pathlib import Path
from datetime import datetime, timedelta

CITIES = [
    "Karachi", "Lahore", "Islamabad",
    "Peshawar", "Quetta"
]

SKILLS = [
    "Python", "python", "PYTHON", "python ",
    "SQL", "sql", "Power BI", "powerbi",
    "Excel", "excel", "Machine Learning",
    "machine learning", "Data Analysis",
    "data analysis", "Node.js", "NodeJS",
    "Communication", "Problem Solving"
]

TITLES = [
    "Data Analyst",
    "Python Developer",
    "Machine Learning Engineer",
    "Business Analyst",
    "AI Engineer",
    "Junior Data Scientist"
]


def generate_data(seed=42, output_dir="data/synthetic"):
    rng = random.Random(seed)

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    # Generate 300 candidates
    candidates = []

    for i in range(300):
        skills = rng.sample(SKILLS, rng.randint(1, 6))

        years = rng.choices(
            [0, 1, 2, 3, 4, 5, 6, 7],
            weights=[25, 20, 15, 12, 10, 8, 6, 4]
        )[0]

        candidates.append({
            "candidate_id": f"C{i + 1:03}",
            "city": rng.choice(CITIES),
            "years_exp": years,
            "raw_skills": ", ".join(skills),
            "resume_text": (
                f"Candidate with {years} years of experience. "
                f"Skills include {', '.join(skills)}."
            )
        })

    # Generate 60 jobs
    jobs = []

    for i in range(60):
        required = rng.sample(SKILLS, 3)
        preferred = rng.sample(SKILLS, 2)

        jobs.append({
            "job_id": f"J{i + 1:03}",
            "title": rng.choice(TITLES),
            "required_skills": ", ".join(required),
            "preferred_skills": ", ".join(preferred),
            "created_at": (
                datetime(2026, 7, 1)
                + timedelta(days=rng.randint(0, 182))
            ).date().isoformat()
        })

    # Generate 1200 applications
    applications = []
    start_date = datetime(2026, 7, 1)

    for i in range(1200):
        applications.append({
            "candidate_id": rng.choice(candidates)["candidate_id"],
            "job_id": rng.choice(jobs)["job_id"],
            "applied_at": (
                start_date
                + timedelta(days=rng.randint(0, 182))
            ).date().isoformat(),
            "shortlisted": rng.randint(0, 1)
        })

    # Save CSV files
    def save_csv(filename, records):
        path = output / filename

        with path.open(
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=list(records[0].keys()),
                lineterminator="\n"
            )

            writer.writeheader()
            writer.writerows(records)

    save_csv("candidates.csv", candidates)
    save_csv("jobs.csv", jobs)
    save_csv("applications.csv", applications)

    return candidates, jobs, applications


if __name__ == "__main__":
    generate_data(seed=42)
    print("Synthetic datasets generated successfully!")
