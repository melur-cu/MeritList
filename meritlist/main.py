from argparse import ArgumentParser
from pathlib import Path
from .utils import excel_files
from .config import DB_PATH, DATA_DIR,DEFAULT_HEADER_ROW, OUTPUT_DIR
from .excel_loader import join_excel_files
#from .merit_service import build_merit_list, persist_merit_list, load_saved_merit


def main() -> None:
    '''
    parser = ArgumentParser(description="Merit list preparation application")
    parser.add_argument("--excel", "-e", required=False, help="Excel file path to import student data")
    parser.add_argument("--db", "-d", default=str(DB_PATH), help="SQLite database file path")
    parser.add_argument("--limit", "-l", type=int, help="Limit number of merit list records to display")
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if args.excel:
        students = load_excel_students(args.excel)
        merit_list = build_merit_list(students)
        persist_merit_list(merit_list)
        print(f"Imported {len(merit_list)} students and saved merit list to {args.db}")
    else:
        merit_list = load_saved_merit(args.limit)
        print(f"Loaded {len(merit_list)} saved merit list records from {args.db}")

    for student in merit_list:
        print(f"{student.rank:>2}. {student.student_id} - {student.name} - {student.score}")
    '''

    print("1. Program started.")
    print("2. Scanning for Excel files in data directory...")
    files = excel_files("/Users/melurphangcho/Downloads/29_May_2026")
    print(f"3. Found {len(files)} Excel files.")
    join_excel_files(files,DEFAULT_HEADER_ROW,OUTPUT_DIR / "merged_students.xlsx")
    
    #print(len(files))
if __name__ == "__main__":
    main()
