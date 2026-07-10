import sys
import logging

# Configure the global log level, destination file, and required format template
logging.basicConfig(
    filename="analyzer.log",
    level=logging.INFO,
    format="%(asctime)s:%(levelname)s:%(message)s"
)

from logic import JobPostingAnalyzer, generate_sample_json

def main():
    logging.info("Starting job posting analysis tool execution.")
    
    if len(sys.argv) > 1:
        json_path = sys.argv[1]
    else:
        json_path = "sample_jobs.json"
        logging.info("No JSON file specified. Using default layout path: %s", json_path)
        
        # We catch potential file writing failures here
        try:
            generate_sample_json(json_path)
        except Exception:
            logging.exception("Failed to write mock initialization sample file.")
            raise

    # Wrap initialization to protect against a bad or missing filename (FileNotFoundError)
    try:
        analyzer = JobPostingAnalyzer(json_path)
    except FileNotFoundError as e:
        logging.error("Execution terminated: Target data file '%s' does not exist.", json_path)
        # Keep print strictly for the absolute final feedback seen by the user on screen
        print(f"Error: The file '{json_path}' could not be found. Check analyzer.log for full details.")
        sys.exit(1)
    except ValueError as e:
        logging.error("Execution terminated: Schema validation structural mismatch in '%s'. Details: %s", json_path, e)
        print("Error: The data file contains structural invalidities. Ingestion halted.")
        sys.exit(1)

    # Let the user know the printout is starting
    logging.info("Generating report display block.")
    analyzer.print_report(top_skills=10)
    logging.info("Execution complete.")


if __name__ == "__main__":
    # Top level master safety net around the main execution block
    try:
        main()
    except Exception:
        logging.exception("Data analyzer engine experienced a fatal unhandled termination sequence.")
        raise