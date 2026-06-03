from pathlib import Path
from typing import Iterable
from .config import DEFAULT_HEADER_ROW,OUTPUT_DIR


from .utils import normalize_text,predict_stream,get_board


from openpyxl import load_workbook, Workbook


#from .models import Student

def join_excel_files(files: Iterable[str], header_row=DEFAULT_HEADER_ROW, out_file: str = OUTPUT_DIR / "merged_students.xlsx") -> str:
    print("4. Joining Excel files...")
    # This function can be implemented to merge multiple Excel files into one if needed.
    # For now, it just returns the first file path for simplicity.
    if not files:
        raise ValueError("No Excel files provided for merging.")
    marged_workbook = Workbook()
    marged_workbook.remove(marged_workbook.active)  # Remove default sheet

    #pwd_total_count = 0

    for count,file in enumerate(files,start=1):
        # if count == 2:
        #     break
        print(f"\t{count}. {file}")
        source_wb = load_workbook(filename=file, data_only=True)
        source_name=Path(file).stem
        source_st = source_wb["Worksheet"]
        source_header_row = next(source_st.iter_rows(min_row=1, max_row=1, values_only=True))
        
        header_map = {
                        col: idx
                        for idx, col in enumerate(source_header_row)
                    }
        #print(header_map)
        col_indices = [
                        header_map[col]
                        for col in header_row
                        if col in header_map
                    ]
        #col_indices = sorted(col_indices)
        print(col_indices)
        #print(f"\t\tSource sheet name: {source_name}{source_wb.sheetnames}")
        #print(f"\t\tHeader row: {header_row}. Column indices: {col_indices}")
        if not col_indices:
                print(f"Warning: No matching columns found in '{col_indices}' of '{source_name}'. Skipping sheet.")
                continue
        merged_st_name      = "MergedSheet"
        accepted_st_name    = "AcceptedStudents"
        pwd_st_name         = "PwdStudents"
        pending_st_name     = "PendingStudents"

        if merged_st_name not in marged_workbook.sheetnames:
            target_st = marged_workbook.create_sheet(title=merged_st_name)
            target_st_acceped = marged_workbook.create_sheet(title=accepted_st_name)
            target_st_pwd = marged_workbook.create_sheet(title=pwd_st_name)
            target_st_pending = marged_workbook.create_sheet(title=pending_st_name)
            #Append header row to all sheets
            header_row.extend(["PREDICTED STREAM"])
            target_st.append(header_row)
            target_st_acceped.append(header_row)
            target_st_pwd.append(header_row)
            target_st_pending.append(header_row)

        else:
            target_st = marged_workbook[merged_st_name]
            target_st_acceped = marged_workbook[accepted_st_name]
            target_st_pwd = marged_workbook[pwd_st_name]
            target_st_pending = marged_workbook[pending_st_name]
        for row in source_st.iter_rows(min_row=2, values_only=True):
            if not any(row):
                continue
            target_row = [row[idx] for idx in col_indices]

            print(f"\n\n======{row[0]}=====\n\n")
            subjects_count_index = int(header_map.get("XII - COUNT OF SUBJECTS", -1))
            
            subject_count = int(row[subjects_count_index] or 0)

            print(f"Subject count: {subject_count}")

            subjects_and_marks_heads = [f"XII SUB {i}" for i in range(1, subject_count + 1)] + [f"XII OBTAINED MARK {i}" for i in range(1, subject_count + 1)]
            subjects_and_marks_indexes = [header_map.get(head, -1) for head in subjects_and_marks_heads]
            subjects_and_makrs_values = [row[idx] for idx in subjects_and_marks_indexes]
            print("\n\n")
            predicted_stream = predict_stream(subjects_and_makrs_values)
            target_row.append(predicted_stream)
            print(predicted_stream)

            board_index_in_header_row  = header_row.index("XII BOARD")
            
            #Update board value to "AHSEC" if it matches any of the values in ARE_AHSEC, otherwise set it to "OTHERS"

            target_row[board_index_in_header_row] = get_board(target_row[board_index_in_header_row] )
            
            print(f"Board: {target_row[board_index_in_header_row]}")

            #1. Appending row to merged sheet
            target_st.append(target_row)
            #2.Appending row to accepted sheet if "ACCEPTED" is in the row
            if "ACCEPTED"  in row:
                target_st_acceped.append(target_row)
            #3. Appending row to pwd sheet if "PWD" is in the row
            pwd_col_index = header_map.get("PwD CATEGORY")
            pwd_value = str(row[pwd_col_index]).strip().upper()

            if pwd_value != "NONE":
                #pwd_total_count += 1
                #print(f"\t\tAppending row to '{pwd_total_count}. {row[90]}':{row[1]}")
                target_st_pwd.append(target_row)
            #4. Appending row to pending sheet if "PENDING" is in the row
            scrutiny_status_col_index = header_map.get("SCRUTINY STATUS")
            scrutiny_status = str(row[scrutiny_status_col_index]).strip().upper()
            print(f"Scrutiny status: {scrutiny_status}")
            if scrutiny_status=="NONE":
                target_st_pending.append(target_row)
        source_wb.close()
    marged_workbook.save(out_file)
    return "Merged file created at: " + str(out_file)


#=========================================
# def load_excel_students(path: str | Path, header_row: int = 1) -> list[Student]:
#     workbook = load_workbook(filename=path, data_only=True)
#     sheet = workbook.active
#     rows = list(sheet.iter_rows(values_only=True))

#     if len(rows) < header_row + 1:
#         raise ValueError("Excel file does not contain header and student data rows.")

#     header = [str(cell).strip().lower() for cell in rows[header_row - 1]]
#     expected = {"student_id", "name", "score"}
#     if not expected.issubset(set(header)):
#         raise ValueError(f"Excel header must include: {', '.join(sorted(expected))}")

#     field_indices = {name: header.index(name) for name in expected}
#     students: list[Student] = []

#     for row in rows[header_row:]:
#         if not any(row):
#             continue
#         student_id = str(row[field_indices["student_id"]]).strip()
#         name = str(row[field_indices["name"]]).strip()
#         score = float(row[field_indices["score"]] or 0)
#         students.append(
#             Student(
#                 student_id=student_id,
#                 name=name,
#                 score=score,
#                 source_data={
#                     "raw_row": [str(cell) if cell is not None else "" for cell in row]
#                 },
#             )
#         )
#     return students
