import json
import sys
from pathlib import Path
from logic import JobPostingAnalyzer


def generate_sample_json(output_path: str = "sample_jobs.json") -> None:
    """Write a sample job postings JSON file for demonstration purposes."""
    sample_data = [
        {
            "title": "Backend Engineer",
            "company": "Acme Corp",
            "skills": ["Python", "Django", "PostgreSQL", "Docker"],
            "salary": 110000,
        },
        {
            "title": "Frontend Developer",
            "company": "Globex",
            "skills": ["JavaScript", "React", "CSS", "TypeScript"],
            "salary": 95000,
        },
        {
            "title": "Data Scientist",
            "company": "Initech",
            "skills": ["Python", "Pandas", "SQL", "Machine Learning"],
            "salary": 120000,
        },
        {
            "title": "DevOps Engineer",
            "company": "Acme Corp",
            "skills": ["Docker", "Kubernetes", "AWS", "Terraform"],
            "salary": 130000,
        },
        {
            "title": "Full Stack Developer",
            "company": "Umbrella Ltd",
            "skills": ["Python", "JavaScript", "React", "PostgreSQL", "AWS"],
            "salary": 105000,
        },
        {
            "title": "ML Engineer",
            "company": "Initech",
            "skills": ["Python", "Machine Learning", "TensorFlow", "Docker"],
            "salary": 135000,
        },
        {
            "title": "Database Admin",
            "company": "Globex",
            "skills": ["SQL", "PostgreSQL", "Oracle", "Performance Tuning"],
            "salary": 90000,
        },
        {
            "title": "Cloud Architect",
            "company": "Umbrella Ltd",
            "skills": ["AWS", "Kubernetes", "Terraform", "Docker"],
            "salary": 145000,
        },
        {
            "title": "Data Analyst",
            "company": "Initech",
            "skills": ["SQL", "Python", "Pandas", "Tableau"],
            "salary": 80000,
        },
        {
            "title": "Site Reliability Engineer",
            "company": "Acme Corp",
            "skills": ["Docker", "Kubernetes", "Python", "AWS", "Monitoring"],
            "salary": 125000,
        },
    ]

    path = Path(output_path)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(sample_data, fh, indent=2)

    print(f"Sample data written to: {path.resolve()}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        json_path = sys.argv[1]
    else:
        json_path = "sample_jobs.json"
        print(
            f"No JSON file specified. "
            f"Generating '{json_path}' with sample data...\n"
        )
        generate_sample_json(json_path)

    analyzer = JobPostingAnalyzer(json_path)
    analyzer.print_report(top_skills=10)
