"""
data/leave_policy.txt
Sample HR Leave Policy Document — used for RAG indexing.
In production, replace this with your actual leave_rules.pdf / hr_manual.pdf
"""

LEAVE_POLICY_TEXT = """
HR LEAVE POLICY MANUAL
Government Organisation — Human Resources Division
Version 3.2 | Effective: April 2024

=============================================================
SECTION 1: CASUAL LEAVE (CL)
=============================================================
1.1 Entitlement
All permanent employees are entitled to 8 (eight) days of Casual Leave per calendar year.
Probationary employees are entitled to CL at the rate of 2/3rd of a day per completed month of service.

1.2 Rules for Casual Leave
- Casual Leave cannot be accumulated or carried forward to the next year.
- Unused Casual Leave lapses on 31st December of each year.
- CL cannot be combined with any other type of leave (EL, HPL, medical leave).
- A maximum of 3 consecutive days of CL can be availed at one time.
- CL cannot be availed for a period exceeding 3 days at a stretch.
- Prior sanction is required; leave cannot be taken without prior approval except in emergencies.
- Casual Leave cannot be encashed.

=============================================================
SECTION 2: EARNED LEAVE (EL)
=============================================================
2.1 Entitlement
Permanent employees earn 30 days of Earned Leave per year (2.5 days per month of service).
EL is credited at the beginning of each calendar year.

2.2 Accumulation and Carry Forward
- Earned Leave can be accumulated up to a maximum of 300 days.
- Unused EL beyond the 300-day cap will lapse automatically.
- EL can be carried forward from one year to the next.

2.3 Encashment at Retirement
- Employees are entitled to encash their Earned Leave at the time of retirement.
- Maximum encashment limit is 300 days of Earned Leave.
- Encashment amount = (Basic Pay + Dearness Allowance) / 30 × Number of EL days encashed.
- Leave encashment is also permissible during Leave Travel Concession (LTC) — maximum 10 days per LTC.

2.4 Rules
- Minimum 10 days of EL can be availed at a time.
- EL requires prior sanction with minimum 15 days' advance notice for duration above 15 days.
- EL can be combined with Half Pay Leave.
- EL cannot be combined with Casual Leave.

=============================================================
SECTION 3: HALF PAY LEAVE (HPL)
=============================================================
3.1 Entitlement
Every employee (permanent and probationary) earns 20 days of Half Pay Leave per year.
HPL is credited at the rate of 10 days on 1st January and 10 days on 1st July every year.

3.2 Rules
- HPL can be accumulated without any upper limit.
- HPL can be availed on medical grounds or for personal reasons.
- HPL can be combined with Earned Leave.
- During HPL, the employee receives half of the basic pay and allowances.
- HPL can be commuted (converted to full pay) — commuted leave of up to 60 days in one spell is permitted.

=============================================================
SECTION 4: MATERNITY LEAVE
=============================================================
4.1 Entitlement
Female employees (permanent or temporary with at least 80 days of service) are entitled to:
- 180 days (6 months) of paid Maternity Leave for the first two deliveries.
- For subsequent deliveries: No maternity leave is granted.

4.2 Additional Provisions
- Maternity leave is fully paid at last drawn salary.
- Maternity leave can be combined with other leave.
- Adoption leave: Female employees adopting a child below the age of one year are entitled to 180 days of Maternity Leave.
- Medical termination leave: 45 days of paid leave for miscarriage or medical termination of pregnancy.

=============================================================
SECTION 5: MEDICAL / SICK LEAVE
=============================================================
5.1 Entitlement
- Employees can avail up to 5 days of medical leave per year without a medical certificate.
- Beyond 5 days, a certificate from a registered medical practitioner is mandatory.
- Extended medical leave beyond 30 days requires approval from a government hospital medical board.

=============================================================
SECTION 6: PATERNITY LEAVE
=============================================================
- Male employees are entitled to 15 days of Paternity Leave on the birth of a child.
- Paternity Leave must be availed within 15 days before or 6 months after the birth of the child.
- Paternity Leave is applicable for a maximum of 2 children.

=============================================================
SECTION 7: LEAVE WITHOUT PAY (LWP / EOL)
=============================================================
- Extra Ordinary Leave (EOL) / Leave Without Pay can be sanctioned when no other leave is available.
- EOL does not count towards increments or pension.
- Maximum continuous EOL is 5 years in an entire service period.

=============================================================
SECTION 8: LEAVE COMBINATION RULES
=============================================================
Allowed Combinations:
- Earned Leave + Half Pay Leave ✅
- Earned Leave + Medical Leave ✅
- HPL + Medical Leave ✅
- Maternity Leave + Any other leave ✅

Not Allowed:
- Casual Leave + Earned Leave ❌
- Casual Leave + Half Pay Leave ❌
- Two types of leave simultaneously ❌

=============================================================
SECTION 9: LEAVE APPLICATION PROCEDURE
=============================================================
9.1 How to Apply
1. Employee submits leave application through the HR portal or in writing to the reporting officer.
2. Reporting officer approves or rejects within 3 working days.
3. For leave exceeding 30 days, Head of Department approval is required.
4. Emergency leave may be applied retrospectively within 3 days of joining duty.

9.2 Leave Cancellation
- Leave can be cancelled with prior intimation.
- Leave already availed cannot be cancelled retrospectively.

=============================================================
SECTION 10: NATIONAL/FESTIVAL HOLIDAYS
=============================================================
- 3 National Holidays per year: Republic Day (26 Jan), Independence Day (15 Aug), Gandhi Jayanti (2 Oct).
- Up to 2 restricted holidays can be availed per year from a list of gazetted holidays.

"""


def get_leave_policy_text() -> str:
    """Return the full leave policy document text."""
    return LEAVE_POLICY_TEXT
