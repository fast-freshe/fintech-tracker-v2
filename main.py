import sys
from logic import JobPostingAnalyzer, generate_sample_json


def main():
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


if __name__ == "__main__":
    main()
