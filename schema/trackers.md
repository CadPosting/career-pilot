# Tracker schemas

All trackers live in `$CAREER_PILOT_DATA/trackers/`. Missing values are the literal `unknown`. Every sheet starts with an `Id` column and a `Decision (yours)` column that only the user fills (e.g. apply / maybe / skip). After writing any xlsx, run `python3 scripts/tidy_xlsx.py <file>` (compact widths and row heights, frozen header, filter).

Review columns (used when a second reviewer checks rows, see modules/academic-apps.md §4):
`Review status | Review corrected value | Review source | Review notes`
Status values: `confirmed, corrected, disputed, could-not-verify, not-reviewed`.

## jobs.xlsx
Id | Decision (yours) | Title | Employer | City/Remote | Source URL | Posted | Deadline | Date checked | Requirements | Visa/permit notes | Salary or stipend | Fit verdict | Fit reason | Status | Notes

## companies.xlsx
Rank | Decision (yours) | Company | Category | Fit strength | Domain | Fit reason | Open roles | Hires foreigners signal | English signal | Team size | Careers URL | Contact page | Website | Source URL | Date checked | Review columns

## masters.xlsx (one row per programme + intake, or per opportunity)
Id | Decision (yours) | Opportunity | University | Country | City | Programme | Degree | Language | Duration | Intake | Fit | Why | Next closing date | Funding deadline | Admission deadline | Cycle | Funding type | Covers | Fee per year | Key requirements | Can apply? | Money covers? | Selection difficulty | Official link | Date checked | Agent check | Review columns | Notes

## scholarships.xlsx
Id | Decision (yours) | Scholarship | Provider | Level | Field scope | Nationality ok | Residence category ok | Academic requirements | Test requirements | Covers tuition | Monthly stipend | Housing | Other benefits | Duration | Obligations | Scholarship deadline | Linked admission deadline | Cycle | Linked programmes (Ids) | Official link | Date checked | Fit verdict | Fit reason | Review columns | Notes

## faculty.xlsx
Rank | Decision (yours) | Name | Title | University | Department | Intake | Match strength | Match reason | Research areas | Recent relevant paper | Email (official page only) | Profile URL | Lab or group | Review columns

## leads.csv (raw social/friend leads, before verification)
ship_name, country, level, field, funding_covers, eligibility_notes, deadline_claimed, official_link, notes
