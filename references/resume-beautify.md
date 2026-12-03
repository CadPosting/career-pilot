# Polishing an existing CV

The user already has a CV and wants it to look better and say more. Flow: read, parse, diagnose, change content only with consent, apply a template.

## Steps

### 1. Read
- **PDF**: read it directly.
- **Word (.docx)**: ask the user to save as PDF or paste the text if the binary cannot be read.
- **Text / Markdown**: read directly.

### 2. Parse into the schema
Split the existing CV into the fields of `schema/resume-data.md`. Mark missing items `[missing]`.

### 3. Diagnose (check against `references/resume-writing-tips.md`, give a short list)
Check each point and list the problems. **Diagnose and report first; do not edit silently.**
- **Bullet quality**: which bullets are duty lists ("responsible for X, involved in Y") rather than results ("did X, which produced Z")? Which have no number?
- **Verbs**: do bullets open with weak phrases (Responsible for / Worked on)?
- **Structure**: is the section order right (a senior person with Education first? a graduate without projects up front?).
- **Length and timeline**: over the page limit, gaps in the timeline, inconsistent formatting.
- **ATS risk**: did the original carry key information in multi-column layouts, text boxes or images?

Write the diagnosis as a list the user can read, for example:
> "Read it. A few things to improve: (1) three bullets have no measurable result; (2) 'responsible for backend development' is a duty, not an outcome; (3) projects should move up. I can fix them one by one, changing wording only and no facts. Shall I start?"

### 4. Change content only with consent
- **Ask first.** After a yes, rewrite the weak bullets one at a time.
- **Wording only, never facts.** Ask the user for any missing number; if they cannot supply it, mark `[to confirm]`. Never make one up.
- Read each rewritten bullet back to the user to confirm.

### 5. Apply a template
Choose a template from `templates/resume/` and build the PDF with `scripts/build_resume.py`. If the user only wants "a nicer skin, content untouched", skip step 4 and go straight to the template.

## Editable variant (optional)

Besides the final HTML, you can offer an editable copy so the user can click and tweak text in the browser before printing to PDF. It is the final HTML plus three additions, with the template design unchanged:
1. Append edit-mode styles at the end of `<style>` (hover highlight, a floating toolbar, and a `@media print` rule that hides the toolbar and highlights).
2. Insert a small floating toolbar right after `<body>` with a "Save as PDF" (print) button and a Lock/Unlock toggle.
3. Add `contenteditable="true" spellcheck="false"` to the root `<div class="page">`.

Constraints: edits live only in the browser and vanish on reload, so tell the user to print to PDF straight after editing. If they change something important (a number, an employer), they must tell you so `resume-data.yaml` stays the source of truth. Skip this variant if the user only wants the final file.
