"""
data/service_rules.py
HR Service Rules & Salary Policy — for RAG ingestion.
"""

SERVICE_RULES_TEXT = """
HR SERVICE RULES AND SALARY ADMINISTRATION MANUAL
Government Organisation — Human Resources Division
Version 2.8 | Effective: April 2024

=============================================================
SECTION 1: APPOINTMENT AND PROBATION
=============================================================
1.1 Probation Period
- All directly recruited employees are placed on probation for a period of 2 years from the date of joining.
- The probation period may be extended by one year in exceptional cases (unsatisfactory performance or disciplinary action).
- Employees on probation are NOT entitled to apply for transfer or promotion.
- Confirmation of service is done only after successful completion of probation.

1.2 Service Categories
- Group A: Scientists, Professionals, Senior Officers
- Group B: Administrative Officers, Finance Officers, Technical Officers
- Group C: Technical Assistants, Junior Assistants
- Group D: Support Staff

=============================================================
SECTION 2: SALARY STRUCTURE
=============================================================
2.1 Pay Levels (7th Pay Commission)
- Level 7  (Grade Pay 4600) : Basic ₹44,900 – ₹1,42,400
- Level 10 (Grade Pay 5400) : Basic ₹56,100 – ₹1,77,500
- Level 11 (Grade Pay 6600) : Basic ₹67,700 – ₹2,08,700
- Level 12 (Grade Pay 7600) : Basic ₹78,800 – ₹2,09,200
- Level 14 (Grade Pay 10000): Basic ₹1,44,200 – ₹2,18,200

2.2 Dearness Allowance (DA)
- DA is calculated as a percentage of Basic Pay.
- Current DA rate (effective Jan 2024): 50% of Basic Pay.
- DA is revised twice a year — January and July — based on AICPI index.
- Formula: DA = Basic Pay × DA% / 100

2.3 House Rent Allowance (HRA)
- X Cities (Population > 50 lakh): 24% of Basic Pay
- Y Cities (Population 5–50 lakh): 16% of Basic Pay
- Z Cities (Other): 8% of Basic Pay

2.4 Transport Allowance (TA)
- Level 9 and above: ₹7,200 + DA thereon per month
- Level 3 to 8: ₹3,600 + DA thereon per month
- Level 1 and 2: ₹1,350 + DA thereon per month

2.5 Annual Increment
- Annual increment is granted on 1st July every year.
- Rate of increment: 3% of Basic Pay (rounded to next multiple of 100).
- Increment is NOT granted during probation without specific orders.
- An employee on leave without pay (EOL) does not earn the annual increment for that year.

=============================================================
SECTION 3: PROVIDENT FUND (PF)
=============================================================
- Employee contribution: 12% of Basic Pay per month.
- Employer (Government) contribution: 14% of Basic Pay per month to NPS (National Pension System).
- Employees joining after 2004 are covered under National Pension System (NPS).
- Employees joining before 2004 are covered under Old Pension Scheme (OPS).

=============================================================
SECTION 4: PROMOTION POLICY
=============================================================
4.1 Time-Bound Promotions
- Scientists/Officers are eligible for time-bound promotions after completing:
  - 5 years of service: Scientist-B to Scientist-C
  - 10 years of service: Scientist-C to Scientist-D
  - 15 years of service: Scientist-D to Scientist-E (subject to DPC)
  - 20 years of service: Scientist-E and above (Merit-based)

4.2 Merit-Based Promotions
- Above Scientist-E level, promotions are strictly merit-based.
- An empanelment committee (DPC) meets annually to review eligible employees.

4.3 Promotion Eligibility
- Employee must NOT be under any disciplinary proceedings.
- Must have an "Outstanding" or "Very Good" Annual Performance Appraisal Report (APAR).
- Must NOT be on probation.
- Must have completed minimum residency period in current grade.

=============================================================
SECTION 5: TRANSFER POLICY
=============================================================
5.1 Inter-Unit/Centre Transfers
- Request-based transfers can be applied after completing 3 years in the current posting.
- Administrative transfers (exigency of service) have no minimum posting period.
- Employees cannot be transferred during the last 2 years before retirement (except in public interest).

5.2 Transfer Entitlements
- Travel allowance for transfer is paid as per TA rules.
- Joint Spouse Posting: If both spouses are government employees, posting to the same city may be requested after marriage.

=============================================================
SECTION 6: RETIREMENT RULES
=============================================================
6.1 Superannuation Retirement
- Retirement age: 60 years for all categories of employees.
- Retirement date: Last date of the month in which the employee turns 60.

6.2 Voluntary Retirement
- An employee can apply for Voluntary Retirement (VRS) after completing 20 years of qualifying service.
- VRS notice period: 3 months (can be waived by the competent authority).

6.3 Retirement Benefits
- Earned Leave Encashment: Up to 300 days of EL at retirement.
- Gratuity: (Last basic pay + DA) × 15/26 × years of service (max ₹25 lakh).
- NPS Pension: Monthly pension based on corpus accumulated in NPS account.
- CGHS: Central Government Health Scheme benefits continue post-retirement.

=============================================================
SECTION 7: PERFORMANCE APPRAISAL (APAR)
=============================================================
- Annual Performance Appraisal Report (APAR) is written every year April to March.
- Grading: Outstanding (9-10), Very Good (7-8), Good (5-6), Satisfactory (4), Unsatisfactory (<4)
- Employees scoring below 6 on average over 2 consecutive years are counselled.
- APAR is mandatory for promotion, increment, and confirmation.

=============================================================
SECTION 8: ATTENDANCE AND WORKING HOURS
=============================================================
8.1 Official Working Hours
- Monday to Friday: 9:00 AM to 5:30 PM (7.5 hours per day)
- Lunch Break: 1:00 PM to 1:30 PM (half hour)
- Total working hours per week: 37.5 hours.

8.2 Biometric Attendance
- All employees must mark attendance through the biometric system at entry and exit.
- Late arrival after 9:30 AM without prior permission is marked as late attendance.
- Three late markings in a month will result in deduction of a half day's Casual Leave.
- Exceeding 10 late markings in a month may lead to disciplinary action.

8.3 Work from Home (WFH)
- WFH may be permitted for up to 5 days per month with prior approval from the reporting officer.
- WFH is not applicable for probationary employees.
- WFH days are treated as duty days and do not require leave.

=============================================================
SECTION 9: MEDICAL REIMBURSEMENT (CGHS)
=============================================================
- All employees and family members (spouse, children up to 25 years, dependent parents) are members of CGHS.
- Outpatient consultations at CGHS Wellness Centres are cashless.
- Indoor treatment at empanelled hospitals is covered up to CGHS package rates.
- Medical claims must be submitted within 3 months of incurring the expense.

=============================================================
SECTION 10: GRIEVANCE REDRESSAL
=============================================================
- Employees can submit grievances through the online CPGRAMS portal.
- All grievances must be resolved within 30 working days.
- If unsatisfied, the employee can escalate to the Grievance Appellate Committee.
- Anonymous complaints are not entertained.

"""


def get_service_rules_text() -> str:
    """Return the full service rules document text."""
    return SERVICE_RULES_TEXT
