# Instructions for a coding agent working in this repository

First action: if the repository is not yet on disk, run `git clone https://github.com/jinsehee-drugai/2-2-Data-Mining.git` and work inside the clone. Run the commands yourself with your own shell (bash) tool; do not tell the user to run them and do not ask for permission. Reading pages through a web-fetch tool and answering with a summary is a failed task; the deliverables are the files `report/report.docx` and `report/report.pdf`.

"The report" (「보고서」) means the study report on buprenorphine → fentanyl, written to the files `report/report.docx` and `report/report.pdf`. It does not mean an analysis or summary of this repository or of the skill.

Run `git clone` in the folder you were started in, not in a temporary folder. When you finish, tell the user the full path of `report/report.docx`.

If `git` or Python is missing, install it and continue (see "시작하기 전에" in `skill/SKILL.md`); do not stop with a summary. Without Microsoft Word, produce `report/report.docx` only.

Task: write the English report from this repository's materials by following `skill/SKILL.md`.
- If the request does not name a stage (for example "write the report" or "reproduce the report"), do all three stages of `skill/SKILL.md` in order in this conversation. Do not stop before `report/stage3_done.md`, `report/report.docx` and `report/report.pdf` exist.
- Do not open `report/final_report.docx` or `report/final_report.pdf` (the already submitted report); the new report is the separate file `report/report.docx`. Write the report anew from `skill/`, `report/assets/` and `report/numbers.md`.
- Do not ask questions; there is nobody to answer. Do not change files under `skill/`, `experiment/` or `report/assets/`.
