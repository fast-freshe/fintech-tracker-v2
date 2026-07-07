CONTEXT

This project analyzes job postings from a JSON file and prints a report. The current implementation is in a single file named `analyzer.py`. This refactor will reorganize the project into multiple files without changing the program's behavior or output. The files affected are `analyzer.py` and the new files `models.py`, `logic.py`, and `main.py`.

## CONSTRAINTS

- Do not change the behavior or output of the program.
- Do not add any new libraries or dependencies.
- Keep the import direction one way only (`main -> logic -> models`).
- Keep all existing function names and behavior the same, only move them to different files if needed.
- Only reorganize the code into multiple files, do not add new features.

## DONE-CRITERIA

- The refactored program runs successfully from `main.py`.
- Running the program with the same sample JSON file produces the same output as the original `analyzer.py`.
- The project is split into `models.py`, `logic.py`, and `main.py`.
- The import direction is `main -> logic -> models` with no circular imports.