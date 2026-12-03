# Resume data: standard structured fields

Every entry path (polish an existing CV, import from LinkedIn, interview from scratch, tailor to a job) first turns the content into this field set, then applies a template. Echo the result back to the user in this format for confirmation. Mark missing items `[missing]` and unconfirmed numbers `[to confirm]`. All values must come from the master profile or from the user in this session (see rules.md).

File: `$CAREER_PILOT_DATA/applications/<YYYY-MM-DD>-<company>-<role>/resume-data.yaml`
Build: `python3 scripts/build_resume.py <resume-data.yaml> --template <name> --pages N`

```yaml
# ---- Header ----
name:            # full name
headline:        # one-line positioning or target role, e.g. "Senior Backend Engineer"
location:        # City, Country (optional; may be omitted when remote)
email:
phone:           # optional
photo:           # optional: image URL or data URI. Only a few templates use it (photo-corporate, photo-minimal); the rest ignore it.
headline_photo:  # optional: true/false. Show the photo next to the headline in templates that support it. Default false. Photo conventions differ by country; ask the user before using one.
links:           # 0-N entries, name + url
  - { name: LinkedIn,  url: }
  - { name: GitHub,    url: }
  - { name: Portfolio, url: }

# ---- Layout controls (optional) ----
pages:           # target page count (1 or 2). Default: 1 for under 10 years of experience, 2 for senior.
sections_order:  # optional list that overrides the default order, e.g.
                 # [summary, education, projects, research, experience, leadership, skills, awards]
                 # Sections omitted from the list are not rendered.

# ---- Summary (optional, 3-4 lines) ----
summary:         # positioning + core strength + what you are looking for; no filler

# ---- Experience (reverse chronological, the most important block) ----
experience:
  - org:         # employer (older files may use `company`; treat as the same field)
    role:
    location:    # optional
    start:       # YYYY-MM
    end:         # YYYY-MM or Present
    status:      # optional: e.g. full-time, part-time, internship, contract
    bullets:     # each one: verb + what you did + measurable result. See references/resume-writing-tips.md
      -
      -

# ---- Research (optional; academic CVs, students, applied-research roles) ----
research:        # same shape as experience
  - org:         # lab, institute or group
    role:        # e.g. Research Assistant, Visiting Student
    location:
    start:
    end:
    status:
    bullets:
      -

# ---- Leadership (optional; clubs, student bodies, volunteering with responsibility) ----
leadership:      # same shape as experience
  - org:
    role:
    location:
    start:
    end:
    status:
    bullets:
      -

# ---- Projects (optional, important for students / career changers / engineers) ----
projects:
  - name:
    role:        # optional
    link:        # optional
    date:        # optional
    bullets:
      -

# ---- Education ----
education:
  - school:
    degree:      # degree + major
    location:    # optional
    start:       # optional
    end:
    detail:      # optional: GPA / honors / relevant courses

# ---- Skills ----
skills:          # grouping looks more professional
  - { group: Languages,  items: [ ] }
  - { group: Frameworks, items: [ ] }
  - { group: Tools,      items: [ ] }

# ---- Optional blocks (omit the whole block if empty) ----
certifications:  # name + issuer + date
awards:          # title + date + note
languages:       # language + level
publications:    # title + venue + date
volunteer:       # org + role + bullets
references:      # optional; name + title + org + email. Include only if the user wants them listed
  - { name: , title: , org: , email: }
```

## Judgement when organizing

- **Section choice**: new graduates and career changers move Projects, Research and Education up; senior people lead with Experience and shrink Education to one line. Use `sections_order` for this instead of editing the template.
- **Consistent dates**: use `YYYY-MM` (or `YYYY`) everywhere, never mixed. `Present` means current.
- **Reverse chronological**: Experience, Research, Leadership, Education and Projects all put the most recent entry first.
- **Check every number**: any percentage, amount, head-count or duration in a bullet is listed separately on echo-back for the user to confirm; if unsure, mark `[to confirm]`.
- **References**: many applications say "references on request" instead. Do not list a person as a reference without the user's explicit say-so, and never invent contact details.
- **Page target**: `pages` is a target, not a license to cut facts or pad. If the content does not fit, ask the user what to drop.

## Extra fields for `timeline-two-column` (built by scripts/build_resume.py)
```yaml
photo: photo.png            # path relative to the YAML file
pages: 2                    # build fails if the PDF isn't this many pages
# Contact block (any of): phone, email, linkedin, github, address, website. `links:` also works.
titles:                     # rename section headings
  experience: WORK EXPERIENCE
layout:                     # one entry per page; section keys per column. Omit for a one-page default.
  - left:  [summary, experience]
    right: [skills, education, certifications, languages]
  - left:  [internships, research, projects]
    right: [leadership, references, contact]
```
Timeline sections (experience, internships, research, projects, leadership, or any custom list key) accept either `start`/`end`/`company`/`location`, or free text `date` (e.g. "FEB 2025 - CURRENTLY · 1Y 10 MONTHS") and `org`. `**bold**` works inside bullets and the summary. Everything else is escaped.
