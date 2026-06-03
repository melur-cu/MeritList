# MeritList

A Python merit list preparation application with:
- `uv` package manager metadata
- SQLite persistence for student records
- Excel upload support for input data

## Structure

- `meritlist/` - application package
- `data/` - persistent SQLite database and upload samples
- `tests/` - unit test scaffolding

## Getting Started

1. Install dependencies with pip:
   ```bash
   python -m pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python meritlist/main.py --excel path/to/students.xlsx
   ```

3. SQLite support is built into Python via `sqlite3`, and data is stored in `data/meritlist.db`.

4. Optional: initialize the database schema manually using the template SQL file:
   ```bash
   sqlite3 data/meritlist.db < data/schema.sql
   ```
