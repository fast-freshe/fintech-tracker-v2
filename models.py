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
