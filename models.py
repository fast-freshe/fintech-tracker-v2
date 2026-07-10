class JobPosting:
    """Represents a single job posting."""

    def __init__(self, title: str, company: str, skills: list, salary=None):
        self.title = title
        self.company = company
        self.skills = [s.strip() for s in skills]
        
        # Enforce ValueError checking logic explicitly if salary text data conversion hits strings
        if salary is not None:
            try:
                self.salary = float(salary)
            except (ValueError, TypeError) as e:
                raise ValueError(f"Invalid salary numeric data layout formatting: {salary}") from e
        else:
            self.salary = None

    def __repr__(self) -> str:
        return (
            f"JobPosting(title={self.title!r}, "
            f"company={self.company!r}, salary={self.salary})"
        )

    @classmethod
    def from_dict(cls, data: dict) -> "JobPosting":
        """Create a JobPosting from a dictionary securely."""
        # If mandatory base identifiers are missing, explicitly drop keys to flag structural defects
        if "title" not in data or "company" not in data:
            raise KeyError(f"Missing crucial structural identity components inside payload data frame.")
            
        return cls(
            title=data.get("title", "Unknown Title"),
            company=data.get("company", "Unknown Company"),
            skills=data.get("skills", []),
            salary=data.get("salary"),
        )