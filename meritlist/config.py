from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
DB_PATH = DATA_DIR / "meritlist.db"
EXCEL_TEMPLATE = ROOT_DIR / "data" / "students_template.xlsx"

DEFAULT_COLUMNS = ["student_id", "name", "score"]
DEFAULT_HEADER_ROW = [
    "FORM NUMBER",
    "Registration ID",
    "SUBJECT 1",
    "SUBJECT 2",
    "XII - COUNT OF SUBJECTS",
    "XII - Total MAXIMUM Marks Calculated By System",
    "XII - Total OBTAINED Marks Calculated By System",
    "XII PERCENTAGE CALCULATED BY SYSTEM",
    "Best 5 - XII Total MAXIMUM Marks Calculated By System",
    "Best 5 - XII Total OBTAINED Marks Calculated By System",
    "Best 5 - XII PERCENTAGE CALCULATED BY SYSTEM",
    "XII PASSING YEAR",
    "SCRUTINY STATUS",
    "XII BOARD",
    "XII SUB 1",
    "XII SUB 2",
    "XII SUB 3",
    "XII SUB 4",
    "XII SUB 5",
    "XII SUB 6",
    "XII OBTAINED MARK 1",
    "XII OBTAINED MARK 2",
    "XII OBTAINED MARK 3",
    "XII OBTAINED MARK 4",
    "XII OBTAINED MARK 5",
    "XII OBTAINED MARK 6",
    "Overall Final Remark from Scrutiny",
    "CATEGORY",
    "PwD CATEGORY"
]

OUTPUT_DIR = ROOT_DIR / "output"

ARE_AHSEC = ["ASSAM STATE SCHOOL EDUCATION BOARD (ERSTWHILE ASSAM HIGHER SECONDARY EDUCATION COUNCIL)",
             "SECONDARY EDUCATION BOARD OF ASSAM (SEBA)"]

SCIENCE_SUBJECTS = {
    "APPLIED MATHEMATICS",
    "BIOLOGY",
    "BIOTECHNOLOGY",
    "BOTANY",
    "CLINICAL BIOCHEMISTRY & MICROB",
    "CHEMISTRY",
    "COMPUTER SCIENCE",
    "COMPUTER SCIENCE (NEW)",
    "COMPUTER SCIENCE & APPLICATION",
    "COMPUTER SCIENCE(OLD)",
    "ARTIFICIAL INTELLIGENCE",
    "GEOGRAPHY",
    "GEOLOGY",
    "INFORMATICS PRAC.",
    "INFORMATICS PRAC. (NEW)",
    "INFORMATICS PRAC. (OLD)",
    "INFORMATION TECHNOLOGY",
    "IT/ITES",
    "MATHEMATICS",
    "OTHER 1 [BOTANY AND ZOOLOGY]",
    "OTHER 1 [BOTANY ZOOLOGY]",
    "OTHER 1 [IT-ITES]",
    "PHYSICS",
    "ZOOLOGY",
    "STATISTICS",
    "ANTHROPOLOGY"
}

DEPARTMENTS = [
    "ANTHROPOLOGY",
    "ARABIC",
    "ARCHAEOLOGY",
    "ASSAMESE",
    "BENGALI",
    "BIOTECHNOLOGY",
    "BODO",
    "BOTANY",
    "CHEMISTRY",
    "COMPUTER APPLICATION",
    "COMPUTER SCIENCE",
    "ECONOMICS",
    "EDUCATION",
    "ENGLISH",
    "GEOGRAPHY",
    "GEOLOGY",
    "HINDI",
    "HISTORY",
    "MASS COMMUNICATION AND JOURNALISM",
    "MATHEMATICS",
    "PHILOSOPHY",
    "PHYSICS",
    "POLITICAL SCIENCE",
    "PSYCHOLOGY",
    "SANSKRIT",
    "SOCIOLOGY",
    "STATISTICS",
    "ZOOLOGY"
]

department_config = {
    dept: {
        "ur_min": 0,
        "res_min": 0,
        "best_three": [],
        "ur_seat": 0,
        "obc_seat": 0,
        "ews_seat": 0,
        "stp_seat": 0,
        "sth_seat": 0,
        "subjects_pass": [],
        "tiebreaker_subject": ""
    }
    for dept in DEPARTMENTS
}