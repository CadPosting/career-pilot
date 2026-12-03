# career-pilot config

Copy to `~/.config/career-pilot/config.md` and edit. The environment variable `CAREER_PILOT_DATA` overrides `data_dir`.

```yaml
data_dir: ~/career-pilot-data          # everything personal lives here, never in the skill folder

# Optional overrides when your files already live elsewhere:
master_profile: profile/master-profile.md   # relative to data_dir, or absolute
resume_data_dir: resume-data                # your resume-data/*.yaml files and photo
output_dir: output                          # finished PDFs
trackers_dir: trackers

default_template: timeline-two-column
default_pages: 2
second_reviewer: codex                      # any agent/model that re-checks tracker rows
```

Data folder layout (created by `modules/get-started.md`):
```
career-pilot-data/
  profile/        master-profile.md, applicant.md, country-notes.md, story-bank/, retracted-claims.md
  resume-data/    general.yaml, photo.png
  applications/   2027-01-15-acme-backend-intern/  (jd.md, fit-report.md, resume-data.yaml, cv.pdf, cover-letter.md, notes.md)
  trackers/       jobs.xlsx, companies.xlsx, masters.xlsx, scholarships.xlsx, faculty.xlsx, leads.csv, review-batches/
  output/
```
