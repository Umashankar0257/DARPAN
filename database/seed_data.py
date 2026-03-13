"""
database/seed_data.py
Run once to create and populate the SQLite HR database with sample data.
Usage: python database/seed_data.py
"""
import sqlite3
import os
import sys
import io
from datetime import date, datetime

# Fix encoding on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

DB_PATH = os.path.join(os.path.dirname(__file__), "hr.db")
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "schema.sql")


def create_database():
    """Create tables from schema.sql and insert sample data."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create tables
    with open(SCHEMA_PATH, "r") as f:
        schema = f.read()
    cursor.executescript(schema)

    # ─────────────────────────────────────────
    # INSERT SAMPLE EMPLOYEES
    # ─────────────────────────────────────────
    employees = [
        (1, "Rajan Kumar",       "Senior Scientist",        "Scientist-D", "Space Research",   "Remote Sensing",  "Optical",     "Dr. Priya Sharma",    "Group A", "2010-06-15", "2038-06-30", "Permanent", "rajan@hr.gov"),
        (2, "Meera Nair",        "Administrative Officer",  "Grade-I",     "Administration",   "HR Division",     "Recruitment", "Suresh Menon",        "Group B", "2015-03-22", "2043-03-31", "Permanent", "meera@hr.gov"),
        (3, "Arvind Patel",      "Technical Assistant",     "TA-II",       "Engineering",      "Propulsion",      "Testing",     "Dr. Rajan Kumar",     "Group C", "2020-09-01", "2048-09-30", "Probation", "arvind@hr.gov"),
        (4, "Sunita Devi",       "Scientist",               "Scientist-B", "Communications",   "Satellite Comm",  "RF Systems",  "Dr. Rajan Kumar",     "Group A", "2018-07-10", "2046-07-31", "Permanent", "sunita@hr.gov"),
        (5, "Krishnamurti S.",   "Director",                "DIR",         "Space Research",   "HQ",              "Operations",  "Secretary",           "Group A", "2005-01-15", "2027-01-31", "Permanent", "krishna@hr.gov"),
        (6, "Fatima Begum",      "Finance Officer",         "FO-II",       "Finance & Accts",  "Payroll",         "Salary",      "Chief Finance",       "Group B", "2013-11-20", "2041-11-30", "Permanent", "fatima@hr.gov"),
        (7, "Vikram Singh",      "Junior Research Fellow",  "JRF",         "Research",         "Astronomy",       "Astrophysics","Dr. Krishnamurti S.", "Group A", "2023-04-01", "2051-04-30", "Probation", "vikram@hr.gov"),
        (8, "Lakshmi Rao",       "Senior Administrative",  "Grade-II",    "Administration",   "HR Division",     "Welfare",     "Suresh Menon",        "Group B", "2009-08-12", "2037-08-31", "Permanent", "lakshmi@hr.gov"),
        (9, "Deepak Joshi",      "Accounts Officer",       "AO-I",        "Finance & Accts",  "Accounts",        "Audit",       "Chief Finance",       "Group B", "2016-12-05", "2044-12-31", "Permanent", "deepak@hr.gov"),
        (10,"Anjali Sharma",     "Scientist",               "Scientist-C", "Remote Sensing",   "Image Processing","Analysis",    "Dr. Rajan Kumar",     "Group A", "2017-02-28", "2045-02-28", "Permanent", "anjali@hr.gov"),
    ]
    cursor.executemany("""
        INSERT OR REPLACE INTO employees
        (employee_id, name, designation, grade, department, division, section,
         reporting_officer, category, date_of_joining, retirement_date,
         service_status, email)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, employees)

    # ─────────────────────────────────────────
    # INSERT LEAVE BALANCES (Year 2026)
    # ─────────────────────────────────────────
    leave_data = [
        # emp_id, CL, EL,  HPL, Medical, Maternity, Year
        (1,  4,  12,  6,  0,   0,   2026),
        (2,  6,  22,  18, 3,   0,   2026),
        (3,  2,  5,   3,  0,   0,   2026),
        (4,  8,  30,  20, 0,  60,   2026),  # Meera is on mat leave
        (5,  1,  8,   4,  0,   0,   2026),
        (6,  5,  15,  10, 0,   0,   2026),
        (7,  7,  3,   2,  0,   0,   2026),
        (8,  3,  18,  12, 5,   0,   2026),
        (9,  6,  20,  15, 2,   0,   2026),
        (10, 8,  25,  20, 0,   0,   2026),
    ]
    cursor.executemany("""
        INSERT OR REPLACE INTO leave_balance
        (employee_id, casual_leave, earned_leave, half_pay_leave,
         medical_leave, maternity_leave, year)
        VALUES (?,?,?,?,?,?,?)
    """, leave_data)

    # ─────────────────────────────────────────
    # INSERT PAYROLL (March 2026)
    # ─────────────────────────────────────────
    payroll_data = [
        # emp_id, basic, DA,      HRA,    TA,    gross,    PF,    net,   month
        (1,  85000, 42500, 17000, 3200, 147700, 10200, 137500, "2026-03"),
        (2,  52000, 26000, 10400, 2400,  90800,  6240,  84560, "2026-03"),
        (3,  35000, 17500,  7000, 1800,  61300,  4200,  57100, "2026-03"),
        (4,  65000, 32500, 13000, 2800, 113300,  7800, 105500, "2026-03"),
        (5, 180000, 90000, 36000, 5600, 311600, 21600, 290000, "2026-03"),
        (6,  55000, 27500, 11000, 2400,  95900,  6600,  89300, "2026-03"),
        (7,  31000, 15500,  6200, 1600,  54300,  3720,  50580, "2026-03"),
        (8,  58000, 29000, 11600, 2400, 101000,  6960,  94040, "2026-03"),
        (9,  60000, 30000, 12000, 2400, 104400,  7200,  97200, "2026-03"),
        (10, 72000, 36000, 14400, 3200, 125600,  8640, 116960, "2026-03"),
    ]
    cursor.executemany("""
        INSERT OR REPLACE INTO payroll
        (employee_id, basic_salary, da, hra, ta, gross_salary,
         pf_deduction, net_salary, pay_month)
        VALUES (?,?,?,?,?,?,?,?,?)
    """, payroll_data)

    # ─────────────────────────────────────────
    # INSERT ATTENDANCE (sample March 2026)
    # ─────────────────────────────────────────
    attendance_data = []
    for emp_id in range(1, 11):
        for day in range(1, 13):  # March 1-12
            date_str = f"2026-03-{day:02d}"
            # Weekends absent
            d = datetime(2026, 3, day)
            if d.weekday() < 5:  # Mon-Fri
                status = "Present"
                check_in = "09:05"
                check_out = "18:00"
                if day == 10 and emp_id == 3:   # Arvind on leave on 10th
                    status = "Leave"
                    check_in = None
                    check_out = None
            else:
                status = "Holiday"
                check_in = None
                check_out = None
            attendance_data.append((emp_id, date_str, status, check_in, check_out))

    cursor.executemany("""
        INSERT OR IGNORE INTO attendance
        (employee_id, attendance_date, status, check_in, check_out)
        VALUES (?,?,?,?,?)
    """, attendance_data)

    conn.commit()
    conn.close()
    print(f"✅ Database created successfully at: {DB_PATH}")
    print("   Tables created: employees, leave_balance, payroll, attendance")
    print("   Sample records: 10 employees | 10 leave records | 10 payroll | attendance logs")


if __name__ == "__main__":
    create_database()
