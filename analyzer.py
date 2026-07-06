"""
JobPostingAnalyzer
==================
Reads job postings from a JSON file, counts the most common skills,
computes the average salary, and prints a summary report.

Review change applied (from Review.md):
  JobPostingAnalyzer.print_report() — low cohesion
    The method was doing two things: building the report string AND
    printing it. It has been split into:
      • build_report()  → analysis + formatting; returns a plain str
      • print_report()  → output only; a thin wrapper around build_report()

Expected JSON structure (list of job objects):
[
    {
        "title": "Software Engineer",
        "company": "Acme Corp",
        "skills": ["Python", "SQL", "Docker"],
        "salary": 95000
    },
    ...
]
"""

import json
from collections import Counter
from pathlib import Path


class JobPosting:
    """Represents a single job posting."""

    def __init__(self, title: str, company: str, skills: list, salary=None):
        self.title = title
        self.company = company
        self.skills = [s.strip() for s in skills]
        self.salary = salary  # annual salary in USD; None if not provided

    def __repr__(self) -> str:
        return (
            f"JobPosting(title={self.title!r}, "
            f"company={self.company!r}, salary={self.salary})"
        )

    @classmethod
    def from_dict(cls, data: dict) -> "JobPosting":
        """Create a JobPosting from a dictionary."""
        return cls(
            title=data.get("title", "Unknown Title"),
            company=data.get("company", "Unknown Company"),
            skills=data.get("skills", []),
            salary=data.get("salary"),
        )


class JobPostingAnalyzer:
    """Analyzes a collection of job postings loaded from a JSON file."""

    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.postings: list[JobPosting] = []
        self._load()

    # ------------------------------------------------------------------
    # Loading
    # ------------------------------------------------------------------

    def _load(self) -> None:
        """Parse the JSON file and populate self.postings."""
        if not self.filepath.exists():
            raise FileNotFoundError(
                f"Job postings file not found: {self.filepath}"
            )

        with self.filepath.open("r", encoding="utf-8") as fh:
            raw = json.load(fh)

        if not isinstance(raw, list):
            raise ValueError(
                "JSON file must contain a top-level list of job objects."
            )

        self.postings = [JobPosting.from_dict(item) for item in raw]

    # ------------------------------------------------------------------
    # Analysis helpers
    # ------------------------------------------------------------------

    def count_skills(self, top_n: int = 10) -> list:
        """Return the top-N most common skills across all postings."""
        all_skills = []
        for posting in self.postings:
            all_skills.extend(posting.skills)
        counter = Counter(all_skills)
        return counter.most_common(top_n)

    def average_salary(self):
        """Compute the average salary, ignoring postings with no salary."""
        salaries = [p.salary for p in self.postings if p.salary is not None]
        if not salaries:
            return None
        return sum(salaries) / len(salaries)

    def salary_range(self):
        """Return (min, max) salaries, or None if no salary data exists."""
        salaries = [p.salary for p in self.postings if p.salary is not None]
        if not salaries:
            return None
        return min(salaries), max(salaries)

    def postings_by_company(self) -> dict:
        """Count how many postings exist per company."""
        counts: dict[str, int] = {}
        for posting in self.postings:
            counts[posting.company] = counts.get(posting.company, 0) + 1
        return dict(sorted(counts.items(), key=lambda x: x[1], reverse=True))

    # ------------------------------------------------------------------
    # Report  — review fix applied here
    # ------------------------------------------------------------------

    def build_report(self, top_skills: int = 10) -> str:
        """Build and return the summary report as a plain string.

        Review fix — print_report low cohesion
        ---------------------------------------
        All analysis and formatting logic lives here. The method returns a
        string, keeping it decoupled from console output: callers can log
        it, write it to a file, assert on it in tests, or display it in a
        UI — without any dependency on stdout.
        """
        divider = "=" * 55
        thin_divider = "-" * 55
        lines: list[str] = []

        lines.append(divider)
        lines.append("         JOB POSTINGS ANALYSIS REPORT")
        lines.append(divider)

        # Overview
        lines.append(f"\n{'Source file':>20}: {self.filepath}")
        lines.append(f"{'Total postings':>20}: {len(self.postings)}")

        # Salary
        lines.append(f"\n{thin_divider}")
        lines.append("  SALARY STATISTICS")
        lines.append(thin_divider)

        avg = self.average_salary()
        sal_range = self.salary_range()
        postings_with_salary = sum(
            1 for p in self.postings if p.salary is not None
        )

        if avg is not None:
            lines.append(f"  {'Postings with salary':<30}: {postings_with_salary}")
            lines.append(f"  {'Average salary':<30}: ${avg:,.2f}")
            if sal_range:
                lines.append(f"  {'Minimum salary':<30}: ${sal_range[0]:,.2f}")
                lines.append(f"  {'Maximum salary':<30}: ${sal_range[1]:,.2f}")
        else:
            lines.append("  No salary data available in the dataset.")

        # Top Skills
        lines.append(f"\n{thin_divider}")
        lines.append(f"  TOP {top_skills} MOST COMMON SKILLS")
        lines.append(thin_divider)

        skill_counts = self.count_skills(top_n=top_skills)
        if skill_counts:
            max_count = skill_counts[0][1]
            bar_width = 20
            for rank, (skill, count) in enumerate(skill_counts, start=1):
                bar_len = int((count / max_count) * bar_width)
                bar = "#" * bar_len
                lines.append(
                    f"  {rank:>2}. {skill:<20} {bar:<{bar_width}} {count:>4}"
                )
        else:
            lines.append("  No skill data found.")

        # Companies
        lines.append(f"\n{thin_divider}")
        lines.append("  POSTINGS BY COMPANY (top 10)")
        lines.append(thin_divider)

        companies = list(self.postings_by_company().items())[:10]
        for company, count in companies:
            lines.append(f"  {company:<35} {count:>4} posting(s)")

        lines.append(f"\n{divider}\n")
        return "\n".join(lines)

    def print_report(self, top_skills: int = 10) -> None:
        """Print the summary report to stdout.

        This is now a thin output-only wrapper around build_report(),
        keeping console I/O separate from analysis and formatting.
        """
        print(self.build_report(top_skills=top_skills))


# ----------------------------------------------------------------------
# Sample data generator (for quick testing)
# ----------------------------------------------------------------------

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


# ----------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------

if __name__ == "__main__":
    import sys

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
