# Student Management System

A lightweight, menu-driven Python console application for managing student academic records using roll-indexed nested dictionaries and a centralized schema table.

- **Source Code:** [student_managment_system.py](./student_managment_system.py) (92 lines, zero external dependencies)
- **Project Report:** [Student_Management_Report.pdf](./Student_Management_Report.pdf) (Sections 1–11)
- **Course:** Python Lab (CS 393) — Group 7, Dr. B. C. Roy Engineering College, Durgapur

## Key Design & Data Structures

- **`students` dictionary:** Maps each unique integer roll number directly to its student record dictionary for **O(1)** lookup.
- **`student_fields` schema dictionary:** Defines field names and Python types in a single place so `add_student()` and `update_student()` handle fields dynamically:

| Field | Type |
| :--- | :--- |
| `Name` | `str` |
| `Age` | `float` |
| `Department` | `str` |
| `CGPA` | `float` |

## Features

1. **Add Student** — Checks for duplicate roll numbers before registering a new student and dynamically prompts for each field in `student_fields`.
2. **Search Student** — Looks up and displays a student's details by roll number, or prints `"Student Not Found"`.
3. **Update Student** — Displays each field's current value inline before overwriting it with the updated input.
4. **Delete Student** — Removes a student record by roll number using `del` and prints a confirmation message.
5. **View All Students** — Prints all stored student records separated by divider lines, or `"No Students Found"` when empty.
6. **Exit** — Cleanly terminates the interactive menu loop.

## How to Run

Requires **Python 3** (no external packages needed).

```bash
python student_managment_system.py
```

## Menu Options

```text
Student Management System

1. Add Student
2. Search Student
3. Update Student
4. Delete Student
5. View All Students
6. Exit
```

## Verification Test Cases

| Test | Input / Condition | Expected Output | Status |
| :---: | :--- | :--- | :---: |
| 1 | Choice 1: Roll=`101`, Name=`Rahul`, Age=`20`, Dept=`CSE`, CGPA=`8.5` | Assigns roll `101` and stores record | Pass |
| 2 | Choice 1: Roll=`101` (duplicate roll number) | Displays `"Student Already Exist"` | Pass |
| 3 | Choice 2: Roll=`101` & Choice 5: View All | Displays Rahul's Name, Age (`20.0`), Department (`CSE`), CGPA (`8.5`) | Pass |
| 4 | Choice 4: Roll=`101`, then Choice 2: Roll=`101` | Confirms deletion, then displays `"Student Not Found"` | Pass |

## Known Limitations & Future Scope

- **Limitations:** Non-numeric input for Roll number, Age, or CGPA raises an unhandled `ValueError`, and records are stored only in memory (not persisted across runs).
- **Future Scope:**
  - Add `try-except ValueError` input validation and change `Age` from `float` to `int`.
  - Add persistent storage using JSON or CSV files.
