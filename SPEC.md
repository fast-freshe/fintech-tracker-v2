# CONTEXT:
This project analyzes job postings from a JSON file and prints a report. The current implementation is in a single file. This refactor will reorganize the project structure without changing the program's behavior. The files affected are the current analyzer file and the new project files created during the refactor.

# Constraints:
- Do not change the behavior or output of the program.
- Do not add any new libraries or dependencies.
- Keep the import direction one way only (main -> logic -> models).
- Keep all existing function names and functionality the same unless moving them to another file.
- Only reorganize the code into multiple files, do not add new features.

# DONE-CRITERIA:
- The program runs successfully from main.py.
- The output is the same as before the refactor when using the same sample JSON file.
- The project is split into models.py, logic.py, and main.py.
- The import direction is main -> logic -> models with no circular imports.