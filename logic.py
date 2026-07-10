import json
import logging
from collections import Counter
from pathlib import Path
from models import JobPosting


class JobPostingAnalyzer:
    """Analyzes a collection of job postings loaded from a JSON file."""

    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.postings: list[JobPosting] = []
        self._load()

    def _load(self) -> None:
        """Parse the JSON file and populate self.postings with robust safety traps."""
        # Requirement check: File missing check throwing clean custom descriptive error
        if not self.filepath.exists():
            raise FileNotFoundError(f"Job postings file target is absent: {self.filepath}")

        try:
            with self.filepath.open("r", encoding="utf-8") as fh:
                raw = json.load(fh)
        except json.JSONDecodeError as e:
            logging.error("Failed to parse file %s: Content is not valid JSON string text.", self.filepath)
            raise ValueError("Corrupt file parsing breakdown") from e

        if not isinstance(raw, list):
            raise ValueError("JSON file must contain a top-level list of job objects.")

        # Ingest items and capture potential KeyError variables safely
        for index, item in enumerate(raw):
            try:
                # Force individual row validation mapping checks
                posting = JobPosting.from_dict(item)
                self.postings.append(posting)
            except KeyError as ke:
                # Logs exactly what failed, which row structure number, and continues gracefully
                logging.warning("Row index %s skipped: Mandatory key column layout %s missing.", index, ke)
                continue
            except ValueError as ve:
                logging.warning("Row index %s skipped due to type casting failure: %s", index, ve)
                continue

        logging.info("Ingestion pipeline finished. Successfully initialized %s records.", len(self.postings))

    def count_skills(self, top_n: int = 10) -> list:
        """Return the top-N most common skills across all postings."""
        all_skills = []
        for posting in self.postings:
            all_skills.extend(posting.skills)
        counter = Counter(all_skills)
        return counter.most_common(top_n)

    def average_salary(self):
        """Compute the average salary, explicitly tracking potential math division bounds."""
        salaries = [p.salary for p in self.postings if p.salary is not None]
        
        # Requirement check: Handling zero counts securely without crashing
        try:
            return sum(salaries) / len(salaries)
        except ZeroDivisionError as zde:
            logging.warning("ZeroDivisionError caught during calculation: No salary records available to divide.")
            return None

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

    def build_report(self, top_skills: int = 10) -> str:
        """Build and return the summary report as a plain string."""
        divider = "=" * 55
        thin_divider = "-" * 55
        lines: list[str] = []

        lines.append(divider)
        lines.append("         JOB POSTINGS ANALYSIS REPORT")
        lines.append(divider)

        lines.append(f"\n{'Source file':>20}: {self.filepath}")
        lines.append(f"{'Total postings':>20}: {len(self.postings)}")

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

        lines.append(f"\n{thin_divider}")
        lines.append("  POSTINGS BY COMPANY (top 10)")
        lines.append(thin_divider)

        companies = list(self.postings_by_company().items())[:10]
        for company, count in companies:
            lines.append(f"  {company:<35} {count:>4} posting(s)")

        lines.append(f"\n{divider}\n")
        return "\n".join(lines)

    def print_report(self, top_skills: int = 10) -> None:
        """Print output-only wrapper around build_report()."""
        print(self.build_report(top_skills=top_skills))


def generate_sample_json(output_path: str = "sample_jobs.json") -> None:
    """Write a sample job postings JSON file for demonstration purposes."""
    # (Keep your existing sample dataset array matching exactly what you provided here)
    sample_data = [
        {"title": "Backend Engineer", "company": "Acme Corp", "skills": ["Python", "Django"], "salary": 110000},
        {"title": "Frontend Developer", "company": "Globex", "skills": ["JavaScript", "React"], "salary": 95000}
    ]

    path = Path(output_path)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(sample_data, fh, indent=2)
        
    logging.info("Sample generation completed. Target path resolved: %s", path.resolve())