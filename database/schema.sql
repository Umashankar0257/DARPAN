-- HR SQL AI Assistant - Database Schema
-- SQLite compatible

-- ============================================================
-- TABLE 1: EMPLOYEES
-- ============================================================
CREATE TABLE IF NOT EXISTS employees (
    employee_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    name            TEXT NOT NULL,
    designation     TEXT NOT NULL,
    grade           TEXT NOT NULL,
    department      TEXT NOT NULL,
    division        TEXT,
    section         TEXT,
    reporting_officer TEXT,
    category        TEXT DEFAULT 'Group A',
    date_of_joining DATE NOT NULL,
    retirement_date DATE NOT NULL,
    service_status  TEXT DEFAULT 'Permanent',
    email           TEXT
);

-- ============================================================
-- TABLE 2: LEAVE BALANCE
-- ============================================================
CREATE TABLE IF NOT EXISTS leave_balance (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id     INTEGER NOT NULL,
    casual_leave    INTEGER DEFAULT 8,
    earned_leave    INTEGER DEFAULT 30,
    half_pay_leave  INTEGER DEFAULT 20,
    medical_leave   INTEGER DEFAULT 0,
    maternity_leave INTEGER DEFAULT 0,
    year            INTEGER NOT NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
);

-- ============================================================
-- TABLE 3: PAYROLL
-- ============================================================
CREATE TABLE IF NOT EXISTS payroll (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id     INTEGER NOT NULL,
    basic_salary    REAL NOT NULL,
    da              REAL DEFAULT 0,
    hra             REAL DEFAULT 0,
    ta              REAL DEFAULT 0,
    gross_salary    REAL NOT NULL,
    pf_deduction    REAL DEFAULT 0,
    net_salary      REAL NOT NULL,
    pay_month       TEXT NOT NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
);

-- ============================================================
-- TABLE 4: ATTENDANCE
-- ============================================================
CREATE TABLE IF NOT EXISTS attendance (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id     INTEGER NOT NULL,
    attendance_date DATE NOT NULL,
    status          TEXT DEFAULT 'Present',
    check_in        TEXT,
    check_out       TEXT,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
);
